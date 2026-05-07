"""
Fixed billing service with over-billing prevention.

SECURITY NOTE: We use bulk_create() for performance, which BYPASSES
the MBItem.save() method (including its over-billing validation).
The service-level check BEFORE bulk_create is the PRIMARY enforcement.
The model save() is a SECONDARY safety net for individual saves only.
"""

from django.db import transaction
from django.db.models import Sum, F
from django.utils import timezone
from decimal import Decimal
from rest_framework.exceptions import ValidationError

from apps.billing.models import MeasurementBook, MBItem, RABill, RABillItem, Deduction
from apps.tender.models import WorkOrder, TenderItem
from apps.core.sequences import generate_document_number


from apps.core.retry import retry_on_deadlock
from apps.core.audit import audit

class BillingService:

    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def create_measurement_book(self, work_order, period_from, period_to, user, items_data):
        """
        Create measurement book with OVER-BILLING PREVENTION.
        """
        mb = MeasurementBook.objects.create(
            tenant=work_order.tenant,
            work_order=work_order,
            mb_number=generate_document_number(work_order.tenant_id, "mb"),
            period_from=period_from,
            period_to=period_to,
            location=work_order.tender.location,
            status="draft",
        )
        # ... items creation ...
        mb_items = []
        total_amount = Decimal("0.00")
        total_quantity = Decimal("0.00")

        for item_data in items_data:
            work_order_item = TenderItem.objects.select_for_update().get(
                id=item_data["work_order_item_id"],
                tender=work_order.tender,
            )

            current_quantity = Decimal(str(item_data["current_quantity"]))

            # ===== OVER-BILLING PREVENTION (PRIMARY) =====
            from apps.core.financial import check_overbilling
            
            validation = check_overbilling(
                current_qty=current_quantity,
                previous_qty=MBItem.objects.filter(
                    work_order_item=work_order_item,
                    measurement_book__status__in=["approved", "submitted"],
                ).aggregate(total=Sum("current_quantity"))["total"] or Decimal("0.00"),
                estimated_qty=work_order_item.estimated_quantity
            )

            if validation["is_exceeded"]:
                raise ValidationError(
                    f"Over-billing prevented for item {work_order_item.item_number}: "
                    f"Cumulative ({validation['cumulative_quantity']}) exceeds "
                    f"estimated quantity ({work_order_item.estimated_quantity}) "
                    f"by {validation['deviation_percentage']:.1f}%. "
                )

            # Calculate amounts
            amount = current_quantity * work_order_item.estimated_rate
            cumulative_amount = (validation["cumulative_quantity"] - current_quantity) * work_order_item.estimated_rate + amount

            mb_item = MBItem(
                tenant=work_order.tenant,
                measurement_book=mb,
                work_order_item=work_order_item,
                item_number=work_order_item.item_number,
                description=work_order_item.description,
                unit=work_order_item.unit,
                rate=work_order_item.estimated_rate,
                previous_quantity=validation["cumulative_quantity"] - current_quantity,
                current_quantity=current_quantity,
                cumulative_quantity=validation["cumulative_quantity"],
                amount=amount,
                cumulative_amount=cumulative_amount,
                deviation_percentage=validation["deviation_percentage"],
                measured_by=user,
                location=item_data.get("location", ""),
            )
            mb_items.append(mb_item)
            total_amount += amount
            total_quantity += current_quantity

        MBItem.objects.bulk_create(mb_items)

        mb.total_measurements = len(mb_items)
        mb.total_quantity = total_quantity
        mb.total_amount = total_amount
        mb.save()

        # FIX: Audit trail
        audit.log(
            action="create",
            obj=mb,
            user=user,
            details=f"Measurement book created for work order {work_order.work_order_number}",
            metadata={
                "work_order_id": work_order.id,
                "total_amount": str(mb.total_amount),
                "item_count": mb.total_measurements,
            },
        )

        return mb

    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def create_ra_bill(self, measurement_book, user, deduction_data=None):
        """Create RA bill from approved measurement book."""
        if measurement_book.status != "approved":
            raise ValidationError("Can only create RA bill from approved measurement book")

        work_order = measurement_book.work_order

        ra_bill = RABill.objects.create(
            tenant=work_order.tenant,
            work_order=work_order,
            measurement_book=measurement_book,
            ra_bill_number=generate_document_number(work_order.tenant_id, "ra_bill"),
            bill_period=f"{measurement_book.period_from.date()} to {measurement_book.period_to.date()}",
            gross_amount=measurement_book.total_amount,
            prepared_by=user,
        )

        for mb_item in measurement_book.items.all():
            previous_cum = RABillItem.objects.filter(
                ra_bill__work_order=work_order,
                mb_item__work_order_item=mb_item.work_order_item,
            ).exclude(ra_bill=ra_bill).aggregate(
                qty=Sum("quantity"), amt=Sum("amount"),
            )

            prev_qty = previous_cum["qty"] or Decimal("0.00")
            prev_amt = previous_cum["amt"] or Decimal("0.00")

            RABillItem.objects.create(
                tenant=work_order.tenant,
                ra_bill=ra_bill,
                mb_item=mb_item,
                item_number=mb_item.item_number,
                description=mb_item.description,
                unit=mb_item.unit,
                rate=mb_item.rate,
                quantity=mb_item.current_quantity,
                amount=mb_item.amount,
                previous_cumulative_quantity=prev_qty,
                previous_cumulative_amount=prev_amt,
                current_cumulative_quantity=prev_qty + mb_item.current_quantity,
                current_cumulative_amount=prev_amt + mb_item.amount,
                net_amount=mb_item.amount,
            )

        # Calculate deductions
        deductions = self._calculate_deductions(ra_bill, deduction_data or {})
        total_deductions = sum(d.amount for d in deductions)

        ra_bill.deductions = total_deductions
        ra_bill.net_amount = ra_bill.gross_amount - total_deductions
        ra_bill.save()

        # FIX: Audit trail
        audit.log(
            action="create",
            obj=ra_bill,
            user=user,
            details=f"RA Bill created from MB {measurement_book.mb_number}",
            metadata={
                "gross_amount": str(ra_bill.gross_amount),
                "deductions": str(ra_bill.deductions),
                "net_amount": str(ra_bill.net_amount),
            },
        )

        return ra_bill

    def _calculate_deductions(self, ra_bill, deduction_data):
        work_order = ra_bill.work_order
        deductions = []

        # Security deposit (first bill only)
        previous_bills = RABill.objects.filter(
            work_order=work_order, status__in=["paid", "passed"],
        ).exclude(id=ra_bill.id)

        if not previous_bills.exists():
            deductions.append(Deduction(
                tenant=ra_bill.tenant,
                ra_bill=ra_bill,
                deduction_type="security",
                description="Security Deposit",
                amount=work_order.security_deposit,
                is_applied=True,
                is_recoverable=True,
            ))

        from apps.core.financial import get_active_policy
        policy = get_active_policy(ra_bill.tenant_id)
        
        # TDS (Income Tax)
        if policy:
            tds_rate = policy.tds_rate
        else:
            tds_rate = Decimal("0.02") # Fallback to 2%

        income_tax = ra_bill.gross_amount * tds_rate
        deductions.append(Deduction(
            tenant=ra_bill.tenant,
            ra_bill=ra_bill,
            deduction_type="tax",
            description=f"Income Tax (TDS {tds_rate*100}%)",
            amount=income_tax,
            percentage=tds_rate * 100,
            is_applied=True,
        ))

        Deduction.objects.bulk_create(deductions)
        return deductions
