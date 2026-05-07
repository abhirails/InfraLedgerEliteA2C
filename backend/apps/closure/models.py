from django.db import models
from django.db.models import JSONField as DjangoJSONField
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal

class QualityTest(models.Model):
    TEST_STATUS = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('retest', 'Retest Required')
    ]
    
    TEST_TYPES = [
        ('material', 'Material Test'),
        ('workmanship', 'Workmanship Test'),
        ('safety', 'Safety Test'),
        ('performance', 'Performance Test'),
        ('environmental', 'Environmental Test')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.CASCADE)
    mb_item = models.ForeignKey('billing.MBItem', on_delete=models.CASCADE, null=True, blank=True)
    
    # Test details
    test_number = models.CharField(max_length=100, unique=True)
    test_type = models.CharField(max_length=20, choices=TEST_TYPES)
    test_name = models.CharField(max_length=500)
    test_standard = models.CharField(max_length=200, blank=True)
    test_method = models.TextField(blank=True)
    
    # Sample details
    sample_location = models.CharField(max_length=500, blank=True)
    sample_date = models.DateTimeField(null=True, blank=True)
    sample_quantity = models.DecimalField(max_digits=15, decimal_places=3, null=True, blank=True)
    sample_identifier = models.CharField(max_length=200, blank=True)
    
    # Results
    test_result = DjangoJSONField(default=dict, blank=True)
    test_status = models.CharField(max_length=20, choices=TEST_STATUS, default='pending')
    pass_fail = models.BooleanField(null=True, blank=True)
    compliance_percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    
    # Testing
    tested_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='conducted_tests')
    test_date = models.DateTimeField(null=True, blank=True)
    test_duration = models.IntegerField(null=True, blank=True)  # in minutes
    
    # Review
    reviewed_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='reviewed_tests')
    review_date = models.DateTimeField(null=True, blank=True)
    review_notes = models.TextField(blank=True)
    
    # Corrective actions
    corrective_actions = DjangoJSONField(default=list, blank=True)
    retest_required = models.BooleanField(default=False)
    retest_date = models.DateTimeField(null=True, blank=True)
    
    # Documents
    test_report = models.FileField(upload_to='quality_tests/reports/', null=True, blank=True)
    photos = DjangoJSONField(default=list, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['tenant', 'test_type']),
            models.Index(fields=['test_status']),
        ]

class SiteInspection(models.Model):
    INSPECTION_TYPES = [
        ('daily', 'Daily Inspection'),
        ('weekly', 'Weekly Inspection'),
        ('monthly', 'Monthly Inspection'),
        ('special', 'Special Inspection'),
        ('final', 'Final Inspection')
    ]
    
    INSPECTION_STATUS = [
        ('scheduled', 'Scheduled'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.CASCADE)
    project = models.ForeignKey('projects.Project', on_delete=models.CASCADE, null=True, blank=True)
    
    # Inspection details
    inspection_number = models.CharField(max_length=100, unique=True)
    inspection_type = models.CharField(max_length=20, choices=INSPECTION_TYPES)
    inspection_date = models.DateTimeField()
    location = models.CharField(max_length=500)
    
    # Team
    inspection_team = DjangoJSONField(default=list, blank=True)
    contractor_representative = models.CharField(max_length=200, blank=True)
    
    # Findings
    inspection_findings = DjangoJSONField(default=list, blank=True)
    non_conformities = DjangoJSONField(default=list, blank=True)
    safety_issues = DjangoJSONField(default=list, blank=True)
    progress_assessment = models.DecimalField(
        max_digits=5, decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00')), MaxValueValidator(Decimal('100.00'))]
    )
    
    # Status
    inspection_status = models.CharField(max_length=20, choices=INSPECTION_STATUS, default='scheduled')
    completed_date = models.DateTimeField(null=True, blank=True)
    
    # Recommendations
    recommendations = DjangoJSONField(default=list, blank=True)
    action_items = DjangoJSONField(default=list, blank=True)
    follow_up_required = models.BooleanField(default=False)
    follow_up_date = models.DateTimeField(null=True, blank=True)
    
    # Documents
    inspection_report = models.FileField(upload_to='inspections/reports/', null=True, blank=True)
    photos = DjangoJSONField(default=list, blank=True)
    sketches = DjangoJSONField(default=list, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['inspection_date']),
            models.Index(fields=['inspection_type']),
        ]

class DefectLiabilityPeriod(models.Model):
    DLP_STATUS = [
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('extended', 'Extended'),
        ('terminated', 'Terminated')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.CASCADE)
    
    # DLP details
    dlp_number = models.CharField(max_length=100, unique=True)
    start_date = models.DateTimeField()
    original_end_date = models.DateTimeField()
    actual_end_date = models.DateTimeField(null=True, blank=True)
    duration_days = models.IntegerField()  # Contractual duration
    
    # Status
    status = models.CharField(max_length=20, choices=DLP_STATUS, default='active')
    completion_certificate_issued = models.BooleanField(default=False)
    completion_certificate_date = models.DateTimeField(null=True, blank=True)
    
    # Defects
    total_defects_reported = models.IntegerField(default=0)
    total_defects_resolved = models.IntegerField(default=0)
    pending_defects = models.IntegerField(default=0)
    
    # Financials
    retention_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    released_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    pending_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Extensions
    extension_reasons = DjangoJSONField(default=list, blank=True)
    total_extensions = models.IntegerField(default=0)
    total_extension_days = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['status']),
            models.Index(fields=['start_date']),
        ]

class DefectReport(models.Model):
    DEFECT_STATUS = [
        ('reported', 'Reported'),
        ('acknowledged', 'Acknowledged'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('rejected', 'Rejected'),
        ('reopened', 'Reopened')
    ]
    
    DEFECT_SEVERITY = [
        ('critical', 'Critical'),
        ('major', 'Major'),
        ('minor', 'Minor'),
        ('cosmetic', 'Cosmetic')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    dlp = models.ForeignKey('DefectLiabilityPeriod', on_delete=models.CASCADE, related_name='defects')
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.CASCADE)
    
    # Defect details
    defect_number = models.CharField(max_length=100, unique=True)
    defect_date = models.DateTimeField(auto_now_add=True)
    location = models.CharField(max_length=500)
    description = models.TextField()
    severity = models.CharField(max_length=20, choices=DEFECT_SEVERITY, default='minor')
    
    # Technical details
    component = models.CharField(max_length=200, blank=True)
    system = models.CharField(max_length=200, blank=True)
    possible_cause = models.TextField(blank=True)
    impact_assessment = models.TextField(blank=True)
    
    # Status
    status = models.CharField(max_length=20, choices=DEFECT_STATUS, default='reported')
    reported_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='reported_defects')
    acknowledged_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='acknowledged_defects')
    resolved_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='resolved_defects')
    
    # Timeline
    acknowledged_date = models.DateTimeField(null=True, blank=True)
    resolution_date = models.DateTimeField(null=True, blank=True)
    target_resolution_date = models.DateTimeField(null=True, blank=True)
    actual_resolution_days = models.IntegerField(null=True, blank=True)
    
    # Resolution
    resolution_method = models.TextField(blank=True)
    resolution_cost = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    preventive_measures = models.TextField(blank=True)
    
    # Verification
    verified_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='verified_defects')
    verification_date = models.DateTimeField(null=True, blank=True)
    verification_notes = models.TextField(blank=True)
    
    # Documents
    photos = DjangoJSONField(default=list, blank=True)
    documents = DjangoJSONField(default=list, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'dlp']),
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['status']),
            models.Index(fields=['severity']),
        ]

class ProjectClosure(models.Model):
    CLOSURE_STATUS = [
        ('initiated', 'Closure Initiated'),
        ('pending_clearances', 'Pending Clearances'),
        ('final_accounts', 'Final Accounts Preparation'),
        ('approval_pending', 'Approval Pending'),
        ('completed', 'Completed')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.CASCADE)
    project = models.ForeignKey('projects.Project', on_delete=models.CASCADE)
    
    # Closure details
    closure_number = models.CharField(max_length=100, unique=True)
    closure_initiation_date = models.DateTimeField(auto_now_add=True)
    actual_completion_date = models.DateTimeField()
    contractual_completion_date = models.DateTimeField()
    
    # Status
    status = models.CharField(max_length=20, choices=CLOSURE_STATUS, default='initiated')
    closure_approved_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='approved_closures')
    closure_date = models.DateTimeField(null=True, blank=True)
    
    # Performance metrics
    time_variance_days = models.IntegerField(default=0)
    cost_variance_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    quality_score = models.DecimalField(
        max_digits=5, decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00')), MaxValueValidator(Decimal('100.00'))]
    )
    safety_score = models.DecimalField(
        max_digits=5, decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00')), MaxValueValidator(Decimal('100.00'))]
    )
    
    # Final accounts
    final_contract_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    total_payments_made = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    retention_released = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    final_settlement_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Clearances
    clearances_obtained = DjangoJSONField(default=list, blank=True)
    pending_clearances = DjangoJSONField(default=list, blank=True)
    
    # Documents
    closure_report = models.FileField(upload_to='closure/reports/', null=True, blank=True)
    as_built_drawings = DjangoJSONField(default=list, blank=True)
    operation_manuals = DjangoJSONField(default=list, blank=True)
    warranty_documents = DjangoJSONField(default=list, blank=True)
    
    # Lessons learned
    lessons_learned = DjangoJSONField(default=list, blank=True)
    recommendations = DjangoJSONField(default=list, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['tenant', 'project']),
            models.Index(fields=['status']),
        ]

class FinalBill(models.Model):
    BILL_STATUS = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('verified', 'Verified'),
        ('approved', 'Approved'),
        ('paid', 'Paid')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    project_closure = models.ForeignKey('ProjectClosure', on_delete=models.CASCADE, related_name='final_bills')
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.CASCADE)
    
    # Bill details
    final_bill_number = models.CharField(max_length=100, unique=True)
    bill_date = models.DateTimeField(auto_now_add=True)
    
    # Financials
    gross_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    net_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    paid_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Deductions
    final_security_deposit = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    final_tax_deductions = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    other_final_deductions = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Status
    status = models.CharField(max_length=20, choices=BILL_STATUS, default='draft')
    prepared_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='prepared_final_bills')
    approved_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='approved_final_bills')
    
    # Timeline
    submitted_date = models.DateTimeField(null=True, blank=True)
    approved_date = models.DateTimeField(null=True, blank=True)
    paid_date = models.DateTimeField(null=True, blank=True)
    
    # Documents
    supporting_documents = DjangoJSONField(default=list, blank=True)
    audit_trail = DjangoJSONField(default=list, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['tenant', 'project_closure']),
            models.Index(fields=['status']),
        ]
