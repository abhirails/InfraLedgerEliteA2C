from django.db import models
from django.db.models import JSONField as DjangoJSONField
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError  # FIX: added import
from decimal import Decimal

class MeasurementBook(models.Model):
    MB_STATUS = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('verified', 'Verified'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.PROTECT)
    project = models.ForeignKey('projects.Project', on_delete=models.CASCADE, null=True, blank=True)
    
    # MB Details
    mb_number = models.CharField(max_length=100)
    mb_date = models.DateTimeField(auto_now_add=True)
    period_from = models.DateTimeField()
    period_to = models.DateTimeField()
    location = models.CharField(max_length=500)
    
    # Measurements
    total_measurements = models.IntegerField(default=0)
    total_quantity = models.DecimalField(max_digits=20, decimal_places=3, default=0)
    total_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Status
    status = models.CharField(max_length=20, choices=MB_STATUS, default='draft')
    verified_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='verified_mbs')
    approved_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='approved_mbs')
    
    # Verification
    verification_date = models.DateTimeField(null=True, blank=True)
    approval_date = models.DateTimeField(null=True, blank=True)
    verification_notes = models.TextField(blank=True)
    
    # Metadata
    remarks = models.TextField(blank=True)
    site_conditions = DjangoJSONField(default=dict, blank=True)
    weather_conditions = DjangoJSONField(default=dict, blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        # FIX: Atomic status locking
        if self.pk:
            original = MeasurementBook.objects.get(pk=self.pk)
            if original.status == 'approved' and self.status != 'approved':
                raise ValidationError("Cannot revert an Approved MB. It is financially locked.")
        super().save(*args, **kwargs)

    class Meta:
        unique_together = ['tenant', 'mb_number']
        indexes = [
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['tenant', 'status']),
            models.Index(fields=['mb_date']),
        ]

class MBItem(models.Model):
    MEASUREMENT_TYPES = [
        ('regular', 'Regular'),
        ('extra', 'Extra Item'),
        ('deviation', 'Deviation'),
        ('revision', 'Revision')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    measurement_book = models.ForeignKey('MeasurementBook', on_delete=models.CASCADE, related_name='items')
    work_order_item = models.ForeignKey('tender.TenderItem', on_delete=models.PROTECT)
    
    # Measurement details
    item_number = models.CharField(max_length=50)
    description = models.TextField()
    unit = models.CharField(max_length=50)
    rate = models.DecimalField(max_digits=15, decimal_places=2)
    
    # Quantities
    previous_quantity = models.DecimalField(max_digits=15, decimal_places=3, default=0)
    current_quantity = models.DecimalField(max_digits=15, decimal_places=3, validators=[MinValueValidator(Decimal('0.001'))])
    cumulative_quantity = models.DecimalField(max_digits=15, decimal_places=3, default=0)
    
    # Calculations
    amount = models.DecimalField(max_digits=20, decimal_places=2)
    cumulative_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Type and compliance
    measurement_type = models.CharField(max_length=20, choices=MEASUREMENT_TYPES, default='regular')
    is_ssr_compliant = models.BooleanField(default=True)
    deviation_percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    
    # Verification
    measured_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='measured_items')
    verified_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='verified_items')
    measurement_date = models.DateTimeField(auto_now_add=True)
    
    # Site details
    location = models.CharField(max_length=500, blank=True)
    drawing_reference = models.CharField(max_length=200, blank=True)
    remarks = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        """Validate business rules before save."""
        # FIX: Strict over-billing check
        if self.work_order_item_id:
            from django.db.models import Sum
            total_billed = MBItem.objects.filter(
                tenant_id=self.tenant_id,
                work_order_item_id=self.work_order_item_id
            ).exclude(pk=self.pk).aggregate(s=Sum('current_quantity'))['s'] or Decimal('0')
            
            proposed_total = total_billed + self.current_quantity
            limit = self.work_order_item.estimated_quantity
            
            if proposed_total > limit:
                if not self.tenant.is_overbilling_allowed:
                    raise ValidationError(
                        f"Cumulative billing ({proposed_total}) exceeds Tendered quantity ({limit}). "
                        f"Overbilling is blocked for your organization."
                    )

    def save(self, *args, **kwargs):
        # FIX: Atomic cumulative calculation using select_for_update + transaction
        from django.db.models import Sum
        from django.db import transaction

        with transaction.atomic():
            # Lock the TenderItem to serialize all MBItem creations for this item
            from apps.tender.models import TenderItem
            TenderItem.objects.select_for_update().get(id=self.work_order_item_id)
            
            # Calculate derived fields before clean
            self.amount = self.current_quantity * self.rate

            if self.pk:
                # Existing record: get previous excluding self
                prev = MBItem.objects.filter(
                    tenant_id=self.tenant_id,
                    work_order_item_id=self.work_order_item_id,
                ).exclude(pk=self.pk).aggregate(s=Sum('current_quantity'))['s'] or Decimal('0')
            else:
                # New record: get all previous approved/submitted MBs for this work order item
                prev = MBItem.objects.filter(
                    tenant_id=self.tenant_id,
                    work_order_item_id=self.work_order_item_id,
                    measurement_book__status__in=["approved", "submitted"],
                ).aggregate(s=Sum('current_quantity'))['s'] or Decimal('0')

            self.previous_quantity = prev
            self.cumulative_quantity = prev + self.current_quantity
            self.cumulative_amount = self.cumulative_quantity * self.rate

            self.clean()
            super().save(*args, **kwargs)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'measurement_book']),
            models.Index(fields=['tenant', 'work_order_item']),
            models.Index(fields=['measurement_type']),
        ]

class RABill(models.Model):
    BILL_STATUS = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('checked', 'Checked'),
        ('passed', 'Passed for Payment'),
        ('paid', 'Paid'),
        ('rejected', 'Rejected')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.PROTECT)
    measurement_book = models.ForeignKey('MeasurementBook', on_delete=models.PROTECT)
    
    # Bill Details
    ra_bill_number = models.CharField(max_length=100)
    bill_date = models.DateTimeField(auto_now_add=True)
    bill_period = models.CharField(max_length=100)
    
    # Financials
    gross_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    net_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Deduction details
    security_deposit = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    income_tax = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    gst = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    labour_cess = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    other_deductions = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Payment
    paid_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    payment_date = models.DateTimeField(null=True, blank=True)
    payment_reference = models.CharField(max_length=200, blank=True)
    
    # Status
    status = models.CharField(max_length=20, choices=BILL_STATUS, default='draft')
    prepared_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='prepared_bills')
    checked_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='checked_bills')
    approved_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='approved_bills')
    
    # Timeline
    submitted_date = models.DateTimeField(null=True, blank=True)
    approved_date = models.DateTimeField(null=True, blank=True)
    paid_date = models.DateTimeField(null=True, blank=True)
    
    # Metadata
    remarks = models.TextField(blank=True)
    audit_trail = DjangoJSONField(default=list, blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['tenant', 'ra_bill_number']
        indexes = [
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['tenant', 'status']),
            models.Index(fields=['bill_date']),
        ]

class RABillItem(models.Model):
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    ra_bill = models.ForeignKey('RABill', on_delete=models.CASCADE, related_name='items')
    mb_item = models.ForeignKey('MBItem', on_delete=models.PROTECT)
    
    # Item details
    item_number = models.CharField(max_length=50)
    description = models.TextField()
    unit = models.CharField(max_length=50)
    rate = models.DecimalField(max_digits=15, decimal_places=2)
    
    # Quantities
    quantity = models.DecimalField(max_digits=15, decimal_places=3)
    amount = models.DecimalField(max_digits=20, decimal_places=2)
    
    # Previous cumulative
    previous_cumulative_quantity = models.DecimalField(max_digits=15, decimal_places=3, default=0)
    previous_cumulative_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Current cumulative
    current_cumulative_quantity = models.DecimalField(max_digits=15, decimal_places=3, default=0)
    current_cumulative_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Deductions
    item_deductions = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    net_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'ra_bill']),
            models.Index(fields=['tenant', 'mb_item']),
        ]

class Deduction(models.Model):
    DEDUCTION_TYPES = [
        ('security', 'Security Deposit'),
        ('tax', 'Income Tax'),
        ('gst', 'GST'),
        ('cess', 'Labour Cess'),
        ('retention', 'Retention Money'),
        ('advance', 'Advance Recovery'),
        ('other', 'Other')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    ra_bill = models.ForeignKey('RABill', on_delete=models.CASCADE, related_name='bill_deductions')
    
    deduction_type = models.CharField(max_length=20, choices=DEDUCTION_TYPES)
    description = models.TextField()
    amount = models.DecimalField(max_digits=20, decimal_places=2)
    percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    
    # Reference
    reference_number = models.CharField(max_length=100, blank=True)
    reference_date = models.DateTimeField(null=True, blank=True)
    
    # Status
    is_applied = models.BooleanField(default=True)
    is_recoverable = models.BooleanField(default=False)
    recovery_period = models.IntegerField(null=True, blank=True)  # in months
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'ra_bill']),
            models.Index(fields=['deduction_type']),
        ]
