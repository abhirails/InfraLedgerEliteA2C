from django.db import models
from django.db.models import JSONField as DjangoJSONField
from django.core.validators import MinValueValidator
from decimal import Decimal

class Tender(models.Model):
    TENDER_STATUS = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('bidding', 'Bidding Open'),
        ('evaluation', 'Under Evaluation'),
        ('awarded', 'Awarded'),
        ('cancelled', 'Cancelled')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    estimate = models.ForeignKey('estimator.ProjectEstimate', on_delete=models.PROTECT)
    tender_number = models.CharField(max_length=100)
    
    # Basic Info
    title = models.CharField(max_length=500)
    department = models.CharField(max_length=200)
    location = models.CharField(max_length=500)
    work_description = models.TextField()
    
    # Timeline
    publish_date = models.DateTimeField(null=True, blank=True)
    bid_opening_date = models.DateTimeField(null=True, blank=True)
    bid_closing_date = models.DateTimeField(null=True, blank=True)
    completion_deadline = models.DateTimeField(null=True, blank=True)
    
    # Financials
    estimated_amount = models.DecimalField(max_digits=20, decimal_places=2)
    earnest_money = models.DecimalField(max_digits=20, decimal_places=2)
    security_deposit = models.DecimalField(max_digits=20, decimal_places=2)
    bid_value = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    
    # Status
    status = models.CharField(max_length=20, choices=TENDER_STATUS, default='draft')
    is_ssr_based = models.BooleanField(default=True)
    
    # Metadata
    terms_conditions = DjangoJSONField(default=dict, blank=True)
    special_conditions = DjangoJSONField(default=dict, blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['tenant', 'tender_number']
        indexes = [
            models.Index(fields=['tenant', 'status']),
            models.Index(fields=['tenant', 'estimate']),
        ]

class TenderItem(models.Model):
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    tender = models.ForeignKey('Tender', on_delete=models.CASCADE, related_name='items')
    boq_item = models.ForeignKey('estimator.BOQItem', on_delete=models.PROTECT)
    
    # Item details
    item_number = models.CharField(max_length=50)
    description = models.TextField()
    unit = models.CharField(max_length=50)
    estimated_quantity = models.DecimalField(max_digits=15, decimal_places=3)
    estimated_rate = models.DecimalField(max_digits=15, decimal_places=2)
    estimated_amount = models.DecimalField(max_digits=20, decimal_places=2)
    
    # SSR reference
    ssr_item = models.ForeignKey('ssr.SSRItem', on_delete=models.PROTECT, null=True, blank=True)
    ssr_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    
    # Bidding constraints
    min_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    max_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'tender']),
            models.Index(fields=['tenant', 'boq_item']),
        ]

class Contractor(models.Model):
    CONTRACTOR_TYPES = [
        ('individual', 'Individual'),
        ('partnership', 'Partnership'),
        ('pvt_ltd', 'Private Limited'),
        ('ltd', 'Public Limited'),
        ('govt', 'Government')
    ]
    
    CLASS_CATEGORIES = [
        ('A', 'Class A'),
        ('B', 'Class B'),
        ('C', 'Class C'),
        ('D', 'Class D'),
        ('E', 'Class E')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    contractor_code = models.CharField(max_length=100)
    
    # Basic Info
    name = models.CharField(max_length=500)
    type = models.CharField(max_length=20, choices=CONTRACTOR_TYPES)
    registration_number = models.CharField(max_length=100, blank=True)
    pan_number = models.CharField(max_length=20, blank=True)
    gstin = models.CharField(max_length=15, blank=True)
    
    # Classification
    class_category = models.CharField(max_length=5, choices=CLASS_CATEGORIES, blank=True)
    work_category = models.CharField(max_length=200, blank=True)
    financial_limit = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    
    # Contact Info
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    pincode = models.CharField(max_length=10, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    
    # Status
    is_blacklisted = models.BooleanField(default=False)
    blacklist_reason = models.TextField(blank=True)
    blacklist_until = models.DateTimeField(null=True, blank=True)
    
    # Performance
    performance_score = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    completed_projects = models.IntegerField(default=0)
    ongoing_projects = models.IntegerField(default=0)
    
    # Documents
    documents = DjangoJSONField(default=dict, blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('tenant', 'contractor_code')
        indexes = [
            models.Index(fields=['tenant', 'contractor_code']),
            models.Index(fields=['tenant', 'class_category']),
            models.Index(fields=['is_blacklisted']),
        ]

class Bid(models.Model):
    BID_STATUS = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('under_evaluation', 'Under Evaluation'),
        ('qualified', 'Qualified'),
        ('disqualified', 'Disqualified'),
        ('awarded', 'Awarded'),
        ('rejected', 'Rejected')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    tender = models.ForeignKey('Tender', on_delete=models.CASCADE, related_name='bids')
    contractor = models.ForeignKey('Contractor', on_delete=models.CASCADE)
    
    # Bid details
    bid_number = models.CharField(max_length=100)
    bid_amount = models.DecimalField(max_digits=20, decimal_places=2)
    bid_date = models.DateTimeField(auto_now_add=True)
    
    # Financials
    earnest_money_deposited = models.BooleanField(default=False)
    security_deposit_offered = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    completion_timeframe = models.IntegerField(null=True, blank=True)  # in days
    
    # Status
    status = models.CharField(max_length=20, choices=BID_STATUS, default='draft')
    evaluation_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    ranking = models.IntegerField(null=True, blank=True)
    
    # Documents
    bid_documents = DjangoJSONField(default=dict, blank=True)
    technical_proposal = models.FileField(upload_to='bids/technical/', null=True, blank=True)
    financial_proposal = models.FileField(upload_to='bids/financial/', null=True, blank=True)
    
    # Evaluation
    evaluation_notes = models.TextField(blank=True)
    disqualified_reason = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('tenant', 'bid_number')
        indexes = [
            models.Index(fields=['tenant', 'tender', 'status']),
            models.Index(fields=['tenant', 'contractor']),
        ]

class BidItem(models.Model):
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    bid = models.ForeignKey('Bid', on_delete=models.CASCADE, related_name='items')
    tender_item = models.ForeignKey('TenderItem', on_delete=models.CASCADE)
    
    # Bid rates
    bid_rate = models.DecimalField(max_digits=15, decimal_places=2)
    bid_quantity = models.DecimalField(max_digits=15, decimal_places=3, null=True, blank=True)
    bid_amount = models.DecimalField(max_digits=20, decimal_places=2)
    
    # Rate analysis
    labour_cost = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    material_cost = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    machinery_cost = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    overhead_cost = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    profit_margin = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    
    # Compliance
    is_compliant = models.BooleanField(default=True)
    compliance_notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['tenant', 'bid', 'tender_item']
        indexes = [
            models.Index(fields=['tenant', 'bid']),
            models.Index(fields=['is_compliant']),
        ]

class ComparativeStatement(models.Model):
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    tender = models.ForeignKey('Tender', on_delete=models.CASCADE, related_name='comparative_statements')
    
    # Statement details
    statement_number = models.CharField(max_length=100)
    prepared_date = models.DateTimeField(auto_now_add=True)
    prepared_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True)
    
    # Results
    l1_bid = models.ForeignKey('Bid', on_delete=models.SET_NULL, null=True, related_name='l1_statements')
    l2_bid = models.ForeignKey('Bid', on_delete=models.SET_NULL, null=True, related_name='l2_statements')
    l3_bid = models.ForeignKey('Bid', on_delete=models.SET_NULL, null=True, related_name='l3_statements')
    
    # Analysis
    amount_saving = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    percentage_saving = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    deviation_analysis = DjangoJSONField(default=dict, blank=True)
    
    # Recommendation
    recommended_bid = models.ForeignKey('Bid', on_delete=models.SET_NULL, null=True, related_name='recommended_statements')
    recommendation_notes = models.TextField(blank=True)
    
    # Approval
    approved_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='approved_statements')
    approval_date = models.DateTimeField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('tenant', 'statement_number')
        indexes = [
            models.Index(fields=['tenant', 'tender']),
            models.Index(fields=['statement_number']),
        ]

class WorkOrder(models.Model):
    WORK_ORDER_STATUS = [
        ('draft', 'Draft'),
        ('issued', 'Issued'),
        ('accepted', 'Accepted'),
        ('commenced', 'Work Commenced'),
        ('completed', 'Completed'),
        ('terminated', 'Terminated')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    tender = models.ForeignKey('Tender', on_delete=models.CASCADE)
    bid = models.ForeignKey('Bid', on_delete=models.CASCADE)
    contractor = models.ForeignKey('Contractor', on_delete=models.CASCADE)
    
    # Order details
    work_order_number = models.CharField(max_length=100)
    order_date = models.DateTimeField(auto_now_add=True)
    acceptance_date = models.DateTimeField(null=True, blank=True)
    commencement_date = models.DateTimeField(null=True, blank=True)
    completion_date = models.DateTimeField(null=True, blank=True)
    
    # Financials
    work_order_amount = models.DecimalField(max_digits=20, decimal_places=2)
    security_deposit = models.DecimalField(max_digits=20, decimal_places=2)
    performance_guarantee = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    
    # Terms
    completion_period = models.IntegerField()  # in days
    liquidated_damages = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    retention_money = models.DecimalField(max_digits=5, decimal_places=2, default=5.0)  # percentage
    
    # Status
    status = models.CharField(max_length=20, choices=WORK_ORDER_STATUS, default='draft')
    termination_reason = models.TextField(blank=True)
    
    # Documents
    work_order_document = models.FileField(upload_to='work_orders/', null=True, blank=True)
    terms_conditions = DjangoJSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('tenant', 'work_order_number')
        indexes = [
            models.Index(fields=['tenant', 'work_order_number']),
            models.Index(fields=['tenant', 'contractor']),
        ]
