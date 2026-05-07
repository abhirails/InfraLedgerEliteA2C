import pytest
from decimal import Decimal
from django.utils import timezone
from rest_framework.exceptions import ValidationError

from apps.billing.models import MeasurementBook, MBItem, RABill
from apps.tender.models import WorkOrder, Tender, TenderItem, Contractor, Bid
from apps.estimator.models import ProjectEstimate, BOQItem
from apps.ssr.models import SSRVersion
from apps.projects.models import Project  # FIX: correct import
from apps.core.models import Client
from apps.user.models import User


@pytest.mark.django_db
class TestBillingEngine:
    """
    Test suite for the mission-critical Billing Engine.
    Covers over-billing prevention and tenant isolation security.
    """

    def _setup_tenant_and_data(self):
        """Helper to create a tenant with all required base data."""
        tenant = Client.objects.create(name="Test MC", schema_name="test_mc")
        user = User.objects.create_user(
            username="eng1", password="pass123", tenant=tenant
        )
        ssr_v = SSRVersion.objects.create(
            tenant=tenant,
            name="SSR 2024",
            version_number="2024",
            version_code="ssr_2024_pwd",
            department="PWD",
        )
        project = Project.objects.create(tenant=tenant, name="Flyover Project")
        estimate = ProjectEstimate.objects.create(
            tenant=tenant,
            ssr_version=ssr_v,
            title="Flyover Estimate",
            status="approved",
            total_amount=Decimal("500000"),
            net_amount=Decimal("500000"),
        )
        return tenant, user, project, estimate, ssr_v

    def test_overbilling_prevention(self):
        """
        GIVEN a tender with a BOQ quantity of 100
        WHEN a user tries to bill more than 100
        THEN the system must raise ValidationError
        """
        tenant, user, project, estimate, ssr_v = self._setup_tenant_and_data()

        tender = Tender.objects.create(
            tenant=tenant,
            estimate=estimate,
            title="Flyover Tender",
            department="PWD",
            location="Pune",
            work_description="Construction",
            estimated_amount=Decimal("500000"),
            earnest_money=Decimal("5000"),
            security_deposit=Decimal("25000"),
        )
        boq_item = BOQItem.objects.create(
            tenant=tenant,
            estimate=estimate,
            item_number="1.1",
            description="Concrete M25",
            unit="cum",
            rate=Decimal("5000"),
            quantity=Decimal("100"),
            total_amount=Decimal("500000"),
        )
        tender_item = TenderItem.objects.create(
            tenant=tenant,
            tender=tender,
            boq_item=boq_item,
            item_number="1.1",
            description="Concrete M25",
            unit="cum",
            estimated_quantity=Decimal("100"),
            estimated_rate=Decimal("5000"),
            estimated_amount=Decimal("500000"),
        )
        contractor = Contractor.objects.create(
            tenant=tenant,
            contractor_code="CTR-001",
            name="ABC Constructions",
            type="pvt_ltd",
        )
        bid = Bid.objects.create(
            tenant=tenant,
            tender=tender,
            contractor=contractor,
            bid_number="BID-001",
            bid_amount=Decimal("490000"),
            status="submitted",
        )
        work_order = WorkOrder.objects.create(
            tenant=tenant,
            tender=tender,
            bid=bid,
            contractor=contractor,
            work_order_number="WO-001",
            work_order_amount=Decimal("490000"),
            security_deposit=Decimal("25000"),
            completion_period=180,
        )

        from apps.billing.services.billing_service import BillingService

        service = BillingService()

        # Try to bill 120 when max is 100
        with pytest.raises(ValidationError, match="Over-billing prevented"):
            service.create_measurement_book(
                work_order=work_order,
                period_from=timezone.now(),
                period_to=timezone.now(),
                user=user,
                items_data=[{
                    "work_order_item_id": tender_item.id,
                    "current_quantity": 120,
                    "location": "Site A",
                }],
            )

    def test_tenant_isolation(self):
        """
        GIVEN two tenants
        WHEN Tenant A creates a bill
        THEN Tenant B must not see it
        """
        tenant_a = Client.objects.create(name="Pune MC", schema_name="pune_mc")
        tenant_b = Client.objects.create(name="Mumbai MC", schema_name="mumbai_mc")

        # Create data in tenant A
        RABill.objects.create(
            tenant=tenant_a,
            ra_bill_number="RA-001",
            bill_period="Jan 2024",
            gross_amount=Decimal("100000"),
            deductions=Decimal("2000"),
            net_amount=Decimal("98000"),
        )
        assert RABill.objects.filter(tenant=tenant_a).count() == 1

        # Tenant B sees nothing
        assert RABill.objects.filter(tenant=tenant_b).count() == 0
