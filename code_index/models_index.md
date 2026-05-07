# Models Code Index

Generated: 2026-05-06 19:36:01
Project root: `/home/abhay/ZAI/Z3.1`
Files indexed: `24`

---

## File List

- `backend/apps/ai_agent/admin.py`
- `backend/apps/ai_agent/models.py`
- `backend/apps/ai_agent/serializers.py`
- `backend/apps/billing/models.py`
- `backend/apps/billing/serializers.py`
- `backend/apps/closure/models.py`
- `backend/apps/core/models.py`
- `backend/apps/documents/api/serializers.py`
- `backend/apps/documents/models.py`
- `backend/apps/estimator/models.py`
- `backend/apps/estimator/serializers.py`
- `backend/apps/integration/models.py`
- `backend/apps/projects/models.py`
- `backend/apps/ssr/models.py`
- `backend/apps/ssr/serializers.py`
- `backend/apps/tenant/models.py`
- `backend/apps/tender/admin.py`
- `backend/apps/tender/models.py`
- `backend/apps/tender/serializers.py`
- `backend/apps/user/models.py`
- `backend/apps/vision/models.py`
- `backend/apps/workflow/admin.py`
- `backend/apps/workflow/models.py`
- `backend/apps/workflow/serializers.py`

---

## Source Code

### File: `backend/apps/ai_agent/admin.py`

```python
from django.contrib import admin

# Register your models here.

```

### File: `backend/apps/ai_agent/models.py`

```python
from django.db import models
import uuid
from django.db.models import JSONField as DjangoJSONField
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal

class AIConversation(models.Model):
    CONVERSATION_TYPES = [
        ('ssr_query', 'SSR Query'),
        ('estimation', 'Estimation Assistance'),
        ('tender', 'Tender Analysis'),
        ('billing', 'Billing Query'),
        ('quality', 'Quality Assurance'),
        ('general', 'General Inquiry')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    user = models.ForeignKey('user.User', on_delete=models.CASCADE)
    
    # Conversation details
    conversation_id = models.CharField(max_length=100, unique=True)
    conversation_type = models.CharField(max_length=20, choices=CONVERSATION_TYPES)
    title = models.CharField(max_length=500)
    
    # Context
    context_entities = DjangoJSONField(default=list, blank=True)
    context_documents = DjangoJSONField(default=list, blank=True)
    context_filters = DjangoJSONField(default=dict, blank=True)
    
    # Status
    is_active = models.BooleanField(default=True)
    total_messages = models.IntegerField(default=0)
    total_tokens = models.IntegerField(default=0)
    
    # Cost tracking
    estimated_cost = models.DecimalField(max_digits=10, decimal_places=4, default=0)
    actual_cost = models.DecimalField(max_digits=10, decimal_places=4, default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    last_activity = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'user']),
            models.Index(fields=['conversation_type']),
            models.Index(fields=['is_active']),
        ]

class AIMessage(models.Model):
    MESSAGE_TYPES = [
        ('user', 'User Message'),
        ('assistant', 'Assistant Response'),
        ('system', 'System Message'),
        ('error', 'Error Message')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    conversation = models.ForeignKey('AIConversation', on_delete=models.CASCADE, related_name='messages')
    user = models.ForeignKey('user.User', on_delete=models.CASCADE, null=True, blank=True)
    
    # Message content
    message_type = models.CharField(max_length=20, choices=MESSAGE_TYPES)
    content = models.TextField()
    formatted_content = models.TextField(blank=True)
    
    # AI metadata
    model_used = models.CharField(max_length=100, blank=True)
    prompt_tokens = models.IntegerField(default=0)
    completion_tokens = models.IntegerField(default=0)
    total_tokens = models.IntegerField(default=0)
    temperature = models.DecimalField(max_digits=3, decimal_places=2, default=0.7)
    
    # References and citations
    citations = DjangoJSONField(default=list, blank=True)
    suggested_actions = DjangoJSONField(default=list, blank=True)
    confidence_score = models.DecimalField(
        max_digits=3, decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00')), MaxValueValidator(Decimal('1.00'))],
        default=1.00
    )
    
    # Performance
    response_time_ms = models.IntegerField(default=0)
    error_message = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'conversation']),
            models.Index(fields=['message_type']),
            models.Index(fields=['created_at']),
        ]
        ordering = ['created_at']

class AIKnowledgeBase(models.Model):
    KNOWLEDGE_TYPES = [
        ('ssr_item', 'SSR Item'),
        ('estimate', 'Estimate'),
        ('boq_item', 'BOQ Item'),
        ('tender', 'Tender'),
        ('contractor', 'Contractor'),
        ('project', 'Project'),
        ('regulation', 'Regulation'),
        ('guideline', 'Guideline'),
        ('faq', 'FAQ')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    
    # Knowledge content
    knowledge_type = models.CharField(max_length=20, choices=KNOWLEDGE_TYPES)
    title = models.CharField(max_length=500)
    content = models.TextField()
    summary = models.TextField(blank=True)
    
    # References
    source_id = models.CharField(max_length=100, blank=True)
    source_type = models.CharField(max_length=100, blank=True)
    source_url = models.CharField(max_length=500, blank=True)
    
    # Embeddings
    embedding_vector = DjangoJSONField(default=list, blank=True)
    embedding_model = models.CharField(max_length=100, blank=True)
    embedding_version = models.CharField(max_length=50, blank=True)
    
    # Metadata
    tags = DjangoJSONField(default=list, blank=True)
    category = models.CharField(max_length=200, blank=True)
    department = models.CharField(max_length=200, blank=True)
    
    # Quality
    confidence_score = models.DecimalField(
        max_digits=3, decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00')), MaxValueValidator(Decimal('1.00'))],
        default=1.00
    )
    review_status = models.CharField(max_length=20, choices=[
        ('draft', 'Draft'),
        ('reviewed', 'Reviewed'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected')
    ], default='draft')
    
    # Usage
    usage_count = models.IntegerField(default=0)
    last_used = models.DateTimeField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'knowledge_type']),
            models.Index(fields=['tenant', 'source_id']),
            models.Index(fields=['tags']),
            models.Index(fields=['category']),
        ]

class AICostTracking(models.Model):
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    user = models.ForeignKey('user.User', on_delete=models.CASCADE, null=True, blank=True)
    
    # Cost details
    date = models.DateField()
    model_name = models.CharField(max_length=100)
    operation_type = models.CharField(max_length=100)
    
    # Usage metrics
    prompt_tokens = models.IntegerField(default=0)
    completion_tokens = models.IntegerField(default=0)
    total_tokens = models.IntegerField(default=0)
    request_count = models.IntegerField(default=0)
    
    # Cost calculations
    prompt_cost = models.DecimalField(max_digits=10, decimal_places=6, default=0)
    completion_cost = models.DecimalField(max_digits=10, decimal_places=6, default=0)
    total_cost = models.DecimalField(max_digits=10, decimal_places=4, default=0)
    
    # Rate information
    prompt_rate = models.DecimalField(max_digits=10, decimal_places=8, default=0)
    completion_rate = models.DecimalField(max_digits=10, decimal_places=8, default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['tenant', 'date', 'model_name', 'operation_type']
        indexes = [
            models.Index(fields=['tenant', 'date']),
            models.Index(fields=['model_name']),
        ]

class AIPromptTemplate(models.Model):
    TEMPLATE_TYPES = [
        ('ssr_query', 'SSR Query'),
        ('rate_analysis', 'Rate Analysis'),
        ('compliance_check', 'Compliance Check'),
        ('quality_check', 'Quality Check'),
        ('risk_assessment', 'Risk Assessment'),
        ('estimation', 'Estimation'),
        ('general', 'General')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    
    # Template details
    template_type = models.CharField(max_length=50, choices=TEMPLATE_TYPES)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    system_prompt = models.TextField()
    user_prompt_template = models.TextField()
    
    # Configuration
    default_model = models.CharField(max_length=100, default='gemini-pro')
    default_temperature = models.DecimalField(max_digits=3, decimal_places=2, default=0.7)
    max_tokens = models.IntegerField(default=1000)
    timeout_seconds = models.IntegerField(default=30)
    
    # Variables
    input_variables = DjangoJSONField(default=list, blank=True)
    output_format = DjangoJSONField(default=dict, blank=True)
    
    # Metadata
    version = models.CharField(max_length=20, default='1.0')
    is_active = models.BooleanField(default=True)
    category = models.CharField(max_length=200, blank=True)
    
    # Usage
    usage_count = models.IntegerField(default=0)
    success_rate = models.DecimalField(
        max_digits=5, decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00')), MaxValueValidator(Decimal('100.00'))],
        default=100.00
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['tenant', 'name', 'version']
        indexes = [
            models.Index(fields=['tenant', 'template_type']),
            models.Index(fields=['is_active']),
        ]


class AIReservation(models.Model):
    """
    Append-only reservation ledger for AI cost tracking.

    Each reservation gets its own row (no overwrite).
    Lifecycle: PENDING → CONFIRMED | CANCELLED | EXPIRED
    Budget = SUM(all rows today) regardless of status.
    Confirmed rows carry actual cost; cancelled rows are zeroed.
    """
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("cancelled", "Cancelled"),
        ("expired", "Expired"),
    ]

    id = models.BigAutoField(primary_key=True)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    user = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL, null=True, blank=True
    )

    # Reservation identity
    reservation_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    # Lifecycle
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    resolved_at = models.DateTimeField(null=True, blank=True)

    # Cost tracking
    estimated_cost = models.DecimalField(max_digits=10, decimal_places=6, default=0)
    actual_prompt_cost = models.DecimalField(max_digits=10, decimal_places=6, default=0)
    actual_completion_cost = models.DecimalField(max_digits=10, decimal_places=6, default=0)
    actual_total_cost = models.DecimalField(max_digits=10, decimal_places=6, default=0)

    # Usage
    model_name = models.CharField(max_length=100, blank=True)
    operation_type = models.CharField(max_length=100, blank=True)
    prompt_tokens = models.IntegerField(default=0)
    completion_tokens = models.IntegerField(default=0)
    total_tokens = models.IntegerField(default=0)

    class Meta:
        db_table = "ai_reservation"
        indexes = [
            models.Index(fields=["tenant", "status", "created_at"]),
            models.Index(fields=["tenant", "created_at"]),
            models.Index(fields=["expires_at", "status"]),
            models.Index(fields=["reservation_id"]),
        ]

class AIDailyBudget(models.Model):
    """
    Single-row-per-tenant-per-day budget tracker.
    Used as an atomic semaphore via select_for_update + F().
    
    This row is the ONLY source of truth for "how much has this
    tenant spent/reserved today". The reservation ledger rows
    are append-only audit trail; this row is the fast counter.
    """
    tenant = models.ForeignKey(
        "core.Client", on_delete=models.CASCADE, related_name="ai_budgets"
    )
    date = models.DateField()
    
    # Running totals — updated atomically via F() expressions
    reserved_amount = models.DecimalField(
        max_digits=12, decimal_places=6, default=Decimal("0")
    )
    confirmed_amount = models.DecimalField(
        max_digits=12, decimal_places=6, default=Decimal("0")
    )
    reservation_count = models.IntegerField(default=0)
    confirmed_count = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "ai_daily_budget"
        unique_together = ("tenant", "date")
        indexes = [
            models.Index(fields=["tenant", "date"]),
        ]

```

### File: `backend/apps/ai_agent/serializers.py`

```python
from rest_framework import serializers
from apps.ai_agent.models import (
    AIConversation, AIMessage, AIKnowledgeBase, AIPromptTemplate
)

class AIMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = AIMessage
        fields = '__all__'

class AIConversationSerializer(serializers.ModelSerializer):
    messages = AIMessageSerializer(many=True, read_only=True)
    
    class Meta:
        model = AIConversation
        fields = '__all__'

class AIKnowledgeBaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = AIKnowledgeBase
        fields = '__all__'

class AIPromptTemplateSerializer(serializers.ModelSerializer):
    class Meta:
        model = AIPromptTemplate
        fields = '__all__'

```

### File: `backend/apps/billing/models.py`

```python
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

```

### File: `backend/apps/billing/serializers.py`

```python
from rest_framework import serializers
from apps.billing.models import (
    MeasurementBook, MBItem, RABill, RABillItem, Deduction
)

class MBItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MBItem
        fields = '__all__'

class MeasurementBookSerializer(serializers.ModelSerializer):
    items = MBItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = MeasurementBook
        fields = '__all__'

class DeductionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Deduction
        fields = '__all__'

class RABillItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = RABillItem
        fields = '__all__'

class RABillSerializer(serializers.ModelSerializer):
    items = RABillItemSerializer(many=True, read_only=True)
    bill_deductions = DeductionSerializer(many=True, read_only=True)
    
    class Meta:
        model = RABill
        fields = '__all__'

```

### File: `backend/apps/closure/models.py`

```python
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

```

### File: `backend/apps/core/models.py`

```python
"""
apps/core/models.py

THE single source of truth for multi-tenancy.
Every FK in the entire system points to core.Client.
The apps.tenant app is retained only as a thin re-export shim
for backward-compatible import paths.
"""

from django.db import models, transaction
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
from decimal import Decimal
from django.utils import timezone
import logging
import threading

logger = logging.getLogger(__name__)


class ProtectedDeleteManager(models.Manager):
    """
    Manager that prevents bulk .delete() on protected models.
    """

    def delete(self):
        """Block queryset.delete() entirely."""
        raise ValidationError(
            "Bulk deletion is not allowed on this protected model."
        )


class Client(models.Model):
    """
    Unified Tenant model.
    Represents an organization (municipal corporation, PWD division, etc.)
    with strict data isolation via foreign-key filtering.
    """

    TIER_CHOICES = [
        ("free", "Free"),
        ("basic", "Basic"),
        ("professional", "Professional"),
        ("enterprise", "Enterprise"),
    ]

    name = models.CharField(max_length=255)
    schema_name = models.CharField(max_length=63, unique=True, db_index=True)

    tier = models.CharField(max_length=20, choices=TIER_CHOICES, default="basic")
    daily_ai_cost_limit = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=100.00,
        validators=[MinValueValidator(Decimal("0.00"))],
    )
    is_active = models.BooleanField(default=True)
    is_default = models.BooleanField(default=False)

    # FIX: Organization-wide financial safety settings
    is_overbilling_allowed = models.BooleanField(
        default=False,
        help_text="Allow MBs to exceed estimated quantities from Work Order",
    )
    allow_unjustified_non_ssr = models.BooleanField(
        default=False,
        help_text="Allow non-SSR items without mandatory remarks/justification",
    )

    created_by_id = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "core_client"
        indexes = [
            models.Index(fields=["schema_name"], name="core_client_schema_idx"),
            models.Index(fields=["is_default"], name="core_client_default_idx"),
            models.Index(fields=["is_active"], name="core_client_active_idx"),
        ]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if self.is_default:
            Client.objects.filter(is_default=True).exclude(pk=self.pk).update(
                is_default=False
            )
        super().save(*args, **kwargs)


class Domain(models.Model):
    """Maps a domain/subdomain to a Client (tenant)."""

    domain = models.CharField(max_length=255, unique=True, db_index=True)
    tenant = models.ForeignKey(
        Client, on_delete=models.CASCADE, related_name="domains"
    )
    is_primary = models.BooleanField(default=True)

    class Meta:
        db_table = "core_domain"

    def __str__(self):
        return self.domain


class FinancialPolicy(models.Model):
    """
    Versioned financial rates tied to an SSR version or date range.
    
    When government rules change (e.g., GST from 18% to 20%),
    create a new FinancialPolicy. Old estimates retain their
    original rates because they reference the policy that was
    active at the time of creation.
    """
    tenant = models.ForeignKey(
        Client, on_delete=models.CASCADE, related_name="financial_policies"
    )
    name = models.CharField(max_length=200)
    
    # Scope: which SSR version or date range this policy applies to
    ssr_version = models.ForeignKey(
        "ssr.SSRVersion",
        on_delete=models.SET_NULL,
        null=True, blank=True,
        help_text="If set, this policy applies only to this SSR version"
    )
    effective_from = models.DateField()
    effective_to = models.DateField(null=True, blank=True)
    
    # ── Tender rates ──
    earnest_money_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0100"),
        help_text="Earnest money as fraction of estimated amount (e.g., 0.01 = 1%)"
    )
    security_deposit_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0500"),
        help_text="Security deposit as fraction of estimated amount"
    )
    
    # ── Estimate surcharge rates ──
    labour_cess_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0100"),
        help_text="Labour cess as fraction of base amount"
    )
    gst_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.1800"),
        help_text="GST as fraction of base amount"
    )
    contingency_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0300"),
        help_text="Contingency as fraction of base amount"
    )
    royalty_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0500"),
        help_text="Royalty as fraction of base amount"
    )
    
    # ── Billing deduction rates ──
    tds_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0200"),
        help_text="TDS as fraction of gross amount"
    )
    retention_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0500"),
        help_text="Retention as fraction of gross amount"
    )
    
    # ── Status ──
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "core_financial_policy"
        ordering = ["-effective_from"]
        indexes = [
            models.Index(fields=["tenant", "is_active", "effective_from"]),
        ]

    def __str__(self):
        return f"{self.name} (from {self.effective_from})"

    def calc_surcharges(self, base_amount: Decimal) -> dict:
        """Calculate all surcharges using THIS policy's rates."""
        labour_cess = base_amount * self.labour_cess_rate
        gst = base_amount * self.gst_rate
        contingency = base_amount * self.contingency_rate
        royalty = base_amount * self.royalty_rate
        other = Decimal("0")

        net = base_amount + labour_cess + gst + contingency + royalty + other

        return {
            "base_amount": base_amount,
            "labour_cess": labour_cess,
            "gst": gst,
            "contingency": contingency,
            "royalty": royalty,
            "other_charges": other,
            "net_amount": net,
            "policy_id": self.id,
            "policy_name": self.name,
        }
class AuditLog(models.Model):
    """
    Centralized audit trail for all critical business actions.
    
    Every mutation that affects financial data, approvals, or
    state transitions should create an AuditLog entry.
    
    This is the compliance backbone — never delete from this table.
    """
    ACTION_TYPES = [
        ("create", "Create"),
        ("update", "Update"),
        ("delete", "Delete"),
        ("submit", "Submit"),
        ("approve", "Approve"),
        ("reject", "Reject"),
        ("return", "Return for Revision"),
        ("lock", "Lock"),
        ("unlock", "Unlock"),
        ("revise", "Create Revision"),
        ("activate", "Activate"),
        ("archive", "Archive"),
        ("promote", "Promote"),
        ("export", "Export"),
        ("evaluate", "Evaluate"),
        ("award", "Award"),
        ("pay", "Pay"),
        ("cancel", "Cancel"),
    ]

    id = models.BigAutoField(primary_key=True)
    
    # Who
    tenant = models.ForeignKey(
        Client, on_delete=models.CASCADE, related_name="audit_logs"
    )
    user = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL, null=True,
        related_name="audit_logs",
    )
    
    # What
    content_type = models.ForeignKey(
        "contenttypes.ContentType", on_delete=models.CASCADE,
    )
    object_id = models.CharField(max_length=255)
    object_repr = models.CharField(max_length=500, blank=True)
    
    # Action
    action = models.CharField(max_length=20, choices=ACTION_TYPES)
    action_details = models.TextField(blank=True, help_text="Human-readable description")
    
    # State tracking
    before_state = models.JSONField(
        default=dict, blank=True,
        help_text="Snapshot of object state BEFORE the action",
    )
    after_state = models.JSONField(
        default=dict, blank=True,
        help_text="Snapshot of object state AFTER the action",
    )
    changes = models.JSONField(
        default=dict, blank=True,
        help_text="Diff of changed fields {field: {old, new}}",
    )
    
    # Context
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    request_path = models.CharField(max_length=500, blank=True)
    request_method = models.CharField(max_length=10, blank=True)
    
    # Metadata
    metadata = models.JSONField(
        default=dict, blank=True,
        help_text="Arbitrary context (e.g., reason, workflow step)",
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    objects = ProtectedDeleteManager()

    class Meta:
        db_table = "core_audit_log"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["tenant", "content_type", "object_id"]),
            models.Index(fields=["tenant", "action"]),
            models.Index(fields=["tenant", "user"]),
            models.Index(fields=["created_at"]),
            models.Index(fields=["tenant", "created_at"]),
        ]

    def __str__(self):
        return f"{self.action} {self.content_type.model}#{self.object_id} by {self.user}"

    class CannotDelete(Exception):
        """Raised when someone tries to delete audit log entries."""
        pass

    def delete(self, *args, **kwargs):
        raise self.CannotDelete(
            "Audit log entries cannot be deleted. "
            "This is a compliance requirement."
        )

```

### File: `backend/apps/documents/api/serializers.py`

```python
# backend/apps/documents/api/serializers.py
from rest_framework import serializers
from apps.documents.models import (
    PDFSourceDocument,
    PDFExtractedPage,
    PDFExtractedTable,
    DynamicTableSchema,
    DynamicCanonicalTable,
    DynamicCanonicalRow
)

class PDFSourceDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PDFSourceDocument
        fields = ["id", "file_name", "status", "page_count", "error_message", "created_at"]

class PDFExtractedPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PDFExtractedPage
        fields = ["id", "page_number", "raw_text", "ocr_used", "confidence"]

class PDFExtractedTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = PDFExtractedTable
        fields = ["id", "table_index", "flattened_headers", "inferred_schema", "confidence"]

class DynamicTableSchemaSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicTableSchema
        fields = ["id", "schema_name", "column_definitions", "confidence"]

class DynamicCanonicalTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicCanonicalTable
        fields = ["id", "name", "table_type", "canonical_schema", "confidence"]

class DynamicCanonicalRowSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicCanonicalRow
        fields = [
            "id", 
            "source_page_number", 
            "source_table_index", 
            "source_row_index",
            "raw_row", 
            "normalized_row", 
            "promoted_fields", 
            "confidence"
        ]

```

### File: `backend/apps/documents/models.py`

```python
# backend/apps/documents/models.py
import uuid
from django.db import models

class PDFSourceDocument(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    uploaded_by = models.ForeignKey("user.User", on_delete=models.SET_NULL, null=True, blank=True)
    original_file = models.FileField(upload_to="pdf_uploads/")
    file_name = models.CharField(max_length=512, blank=True, null=True)
    file_type = models.CharField(max_length=50, default="pdf")
    status = models.CharField(max_length=50, default="pending")
    page_count = models.IntegerField(default=0)
    extraction_method = models.CharField(max_length=50, blank=True, null=True)
    metadata = models.JSONField(default=dict)
    error_message = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'pdf_source_document'

class PDFExtractedPage(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="pages")
    page_number = models.IntegerField()
    raw_text = models.TextField(blank=True, null=True)
    markdown_text = models.TextField(blank=True, null=True)
    layout_blocks = models.JSONField(default=list)
    extraction_method = models.CharField(max_length=50, blank=True, null=True)
    ocr_used = models.BooleanField(default=False)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'pdf_extracted_page'
        unique_together = ["document", "page_number"]

class PDFExtractedTable(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="tables")
    page = models.ForeignKey(PDFExtractedPage, on_delete=models.CASCADE, related_name="tables")
    table_index = models.IntegerField()
    extraction_method = models.CharField(max_length=50, blank=True, null=True)
    raw_table = models.JSONField(default=list)
    raw_cells = models.JSONField(default=list)
    bbox = models.JSONField(default=dict)
    detected_headers = models.JSONField(default=list)
    flattened_headers = models.JSONField(default=list)
    inferred_schema = models.JSONField(default=dict)
    row_count = models.IntegerField(default=0)
    column_count = models.IntegerField(default=0)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'pdf_extracted_table'
        unique_together = ["page", "table_index"]

class PDFExtractedRow(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="rows")
    page = models.ForeignKey(PDFExtractedPage, on_delete=models.CASCADE, related_name="extracted_rows")
    table = models.ForeignKey(PDFExtractedTable, on_delete=models.CASCADE, related_name="rows")
    row_index = models.IntegerField()
    raw_row = models.JSONField(default=dict)
    normalized_row = models.JSONField(default=dict)
    row_type = models.CharField(max_length=50, default="data")
    row_hash = models.CharField(max_length=128, db_index=True)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'pdf_extracted_row'
        unique_together = ["table", "row_index"]

class DynamicTableSchema(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="schemas")
    schema_name = models.CharField(max_length=255)
    schema_signature = models.CharField(max_length=128, db_index=True)
    column_definitions = models.JSONField(default=dict)
    header_groups = models.JSONField(default=list)
    detected_table_type = models.CharField(max_length=100, blank=True, null=True)
    confidence = models.FloatField(default=0.0)
    sample_rows = models.JSONField(default=list)
    source_tables = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'dynamic_table_schema'
        unique_together = ["document", "schema_signature"]

class DynamicCanonicalTable(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="canonical_tables")
    name = models.CharField(max_length=255)
    table_type = models.CharField(max_length=100, blank=True, null=True)
    schema_signature = models.CharField(max_length=128, db_index=True)
    canonical_schema = models.JSONField(default=dict)
    column_map = models.JSONField(default=dict)
    source_table_ids = models.JSONField(default=list)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'dynamic_canonical_table'
        unique_together = ["document", "schema_signature"]

class DynamicHeaderGroup(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="header_groups")
    canonical_table = models.ForeignKey(DynamicCanonicalTable, on_delete=models.CASCADE, related_name="header_groups")
    source_page_number = models.IntegerField(default=0)
    source_table_index = models.IntegerField(default=0)
    header_rows = models.JSONField(default=list)
    flattened_headers = models.JSONField(default=list)
    normalized_header_map = models.JSONField(default=dict)
    header_signature = models.CharField(max_length=128, db_index=True)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'dynamic_header_group'
        unique_together = ["canonical_table", "header_signature"]

class DynamicCanonicalRow(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="canonical_rows")
    canonical_table = models.ForeignKey(DynamicCanonicalTable, on_delete=models.CASCADE, related_name="rows")
    header_group = models.ForeignKey(DynamicHeaderGroup, on_delete=models.SET_NULL, null=True, blank=True, related_name="rows")
    source_page_number = models.IntegerField(default=0)
    source_table_index = models.IntegerField(default=0)
    source_row_index = models.IntegerField(default=0)
    raw_row = models.JSONField(default=dict)
    normalized_row = models.JSONField(default=dict)
    promoted_fields = models.JSONField(default=dict)
    row_signature = models.CharField(max_length=128, db_index=True)
    row_hash = models.CharField(max_length=128, db_index=True)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'dynamic_canonical_row'
        unique_together = ["canonical_table", "row_signature"]

```

### File: `backend/apps/estimator/models.py`

```python
from django.db import models, transaction
from django.core.exceptions import ValidationError
from django.db.models import JSONField as DjangoJSONField, Sum
from django.core.validators import MinValueValidator
from django.utils import timezone
import uuid, hashlib, json
from decimal import Decimal

class ProjectEstimate(models.Model):
    """Estimate bound to a specific SSR version with immutable locking."""
    ESTIMATE_STATUS = [
        ('draft', 'Draft'), ('submitted', 'Submitted'), ('under_review', 'Under Review'),
        ('approved', 'Approved'), ('locked', 'Locked'), ('rejected', 'Rejected'), ('superseded','Superseded')
    ]

    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    # Identity & version chain
    estimate_number = models.CharField(max_length=100, db_index=True)
    version = models.IntegerField(default=1)
    title = models.CharField(max_length=255)
    location = models.CharField(max_length=255, blank=True)
    department = models.CharField(max_length=100, blank=True)
    estimate_type = models.CharField(max_length=50, blank=True)
    funding_source = models.CharField(max_length=100, blank=True)
    scheme = models.CharField(max_length=255, blank=True)
    
    parent_version = models.ForeignKey('self', null=True, blank=True,
                                      on_delete=models.SET_NULL,
                                      related_name='child_versions')
    version_chain = models.CharField(max_length=500, blank=True)   # CSV of UUIDs

    # SSR binding (critical)
    ssr_version = models.ForeignKey('ssr.SSRVersion', on_delete=models.PROTECT,
                                    related_name='estimates')
    ssr_snapshot = DjangoJSONField(default=dict)          # Immutable snapshot copy
    ssr_checksum = models.CharField(max_length=64, blank=True)

    # State
    status = models.CharField(max_length=20, choices=ESTIMATE_STATUS, default='draft')
    is_locked = models.BooleanField(default=False)         # Once locked => immutable
    lock_reason = models.TextField(blank=True)
    lock_authority = models.CharField(max_length=200, blank=True)

    # Financial aggregates (frozen when locked)
    total_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    labour_cess = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    gst = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    contingency = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    royalty = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    other_charges = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    net_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)

    # FIX: Reference to the financial policy used for this estimate
    # This ensures rate changes don't retroactively affect locked estimates
    financial_policy = models.ForeignKey(
        'core.FinancialPolicy',
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='estimates',
        help_text="Financial policy active at the time of estimate creation",
    )

    # Government sanction fields (optional)
    government_sanction_no = models.CharField(max_length=100, blank=True)
    sanction_date = models.DateField(null=True, blank=True)
    technical_sanction_no = models.CharField(max_length=100, blank=True)

    # Audit
    created_by = models.ForeignKey('user.User', null=True, on_delete=models.SET_NULL,
                                 related_name='created_estimates')
    reviewed_by = models.ForeignKey('user.User', null=True, on_delete=models.SET_NULL,
                                 related_name='reviewed_estimates')
    approved_by = models.ForeignKey('user.User', null=True, on_delete=models.SET_NULL,
                                 related_name='approved_estimates')
    locked_by = models.ForeignKey('user.User', null=True, on_delete=models.SET_NULL,
                                 related_name='locked_estimates')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    locked_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ('tenant','estimate_number','version')
        indexes = [
            models.Index(fields=('tenant','status')),
            models.Index(fields=('tenant','ssr_version')),
            models.Index(fields=('is_locked',)),
            models.Index(fields=('uuid',)),
            models.Index(fields=('version_chain',)),
        ]

    def save(self, *args, **kwargs):
        if not self.version_chain:
            if self.parent_version:
                self.version_chain = f"{self.parent_version.version_chain},{self.uuid}"
            else:
                self.version_chain = str(self.uuid)

        if self.pk and self.is_locked:
            orig = ProjectEstimate.objects.get(pk=self.pk)
            if self._has_critical_changes(orig):
                raise ValidationError("Locked estimate cannot be altered")

            # FIX: Prevent financial_policy change on locked estimates
            if orig.financial_policy_id != self.financial_policy_id:
                raise ValidationError(
                    "Cannot change financial policy on a locked estimate. "
                    "The policy was frozen at approval time to ensure "
                    "reproducible calculations."
                )

        # Auto-assign financial policy on first save if not set
        if not self.pk and not self.financial_policy_id and self.ssr_version_id:
            from apps.core.financial import get_active_policy
            policy = get_active_policy(self.tenant_id, self.ssr_version_id)
            if policy:
                self.financial_policy = policy
            else:
                # FIX: Fail fast if no policy found — critical for financial integrity
                raise ValidationError(
                    f"No active Financial Policy found for tenant '{self.tenant.name}' "
                    f"and SSR version '{self.ssr_version.name}'. "
                    f"Please configure a policy before creating estimates."
                )

        super().save(*args, **kwargs)

    def _has_critical_changes(self, original):
        change_fields = [
            'total_amount', 'net_amount', 'ssr_version', 'ssr_snapshot',
            'labour_cess', 'gst', 'contingency', 'royalty', 'other_charges',
            'financial_policy',  # FIX: Added
        ]
        for f in change_fields:
            if getattr(self, f) != getattr(original, f):
                return True
        return False

    # --------------------------------------------------------------------
    # LOCKING MECHANISM
    # --------------------------------------------------------------------
    def lock_estimate(self, user, authority, reason=''):
        """Move estimate to immutable, locked state."""
        if self.status != 'approved' and self.status != 'locked':
             # Allow re-locking if already locked to update snapshots if needed, 
             # but usually once locked, it's done.
             pass
             
        with transaction.atomic():
            # Build SSR snapshot (deep copy of version snapshot + BOQ items)
            self._create_ssr_snapshot()
            # Generate BOQ & financial snapshots
            boq_snap = self._create_boq_snapshot()
            fin_snap = self._create_financial_snapshot()
            # Mark as locked
            self.is_locked = True
            self.status = 'locked'
            self.lock_reason = reason
            self.lock_authority = authority
            self.locked_by = user
            self.locked_at = timezone.now()
            self.save(update_fields=('is_locked','status','lock_reason','lock_authority',
                                   'locked_by','locked_at'))
            return {'boq_snapshot': boq_snap, 'financial_snapshot': fin_snap}

    def _create_ssr_snapshot(self):
        """Copy SSR version snapshot into estimate for immutability."""
        if not self.ssr_version.snapshot_data:
            # If no snapshot in version, create it now (fallback)
            self.ssr_version._create_snapshot()
            
        self.ssr_snapshot = self.ssr_version.snapshot_data
        self.ssr_checksum = self.ssr_version.checksum
        self.save(update_fields=('ssr_snapshot','ssr_checksum'))

    def _create_boq_snapshot(self):
        """Snapshot of all BOQ items attached to this estimate."""
        snap = {
            'items': [self._serialize_boq_item(item) for item in self.boq_items.all()],
            'totals': {
                'quantity': float(self.boq_items.aggregate(Sum('quantity'))['quantity__sum'] or 0),
                'amount': float(self.total_amount or 0)
            }
        }
        checksum = self._calc_checksum(snap)
        return BOQSnapshot.objects.create(
            tenant=self.tenant,
            estimate=self,
            snapshot_data=snap,
            checksum=checksum,
            created_by=self.locked_by
        )

    def _serialize_boq_item(self, boq_item):
        data = {
            'uuid': str(boq_item.uuid),
            'item_number': boq_item.item_number,
            'description': boq_item.description,
            'unit': boq_item.unit,
            'rate': float(boq_item.rate) if boq_item.rate else None,
            'quantity': float(boq_item.quantity) if boq_item.quantity else None,
            'total_amount': float(boq_item.total_amount) if boq_item.total_amount else None,
            'ssr_reference': {
                'item_code': boq_item.ssr_item.item_code if boq_item.ssr_item else None,
                'ssr_version': self.ssr_version.version_number
            } if boq_item.is_ssr_based else None,
            'rate_breakdown': {
                'labour': float(boq_item.labour_rate) if boq_item.labour_rate else None,
                'material': float(boq_item.material_rate) if boq_item.material_rate else None,
                'machinery': float(boq_item.machinery_rate) if boq_item.machinery_rate else None,
            }
        }
        return data

    def _create_financial_snapshot(self):
        """Snapshot of financial calculations."""
        snap = {
            'base_amount': float(self.total_amount or 0),
            'additions': {
                'labour_cess': float(self.labour_cess or 0),
                'gst': float(self.gst or 0),
                'contingency': float(self.contingency or 0),
                'royalty': float(self.royalty or 0),
                'other_charges': float(self.other_charges or 0),
            },
            'net_amount': float(self.net_amount or 0),
        }
        checksum = self._calc_checksum(snap)
        return FinancialSnapshot.objects.create(
            tenant=self.tenant, estimate=self,
            snapshot_data=snap,
            checksum=checksum,
            created_by=self.locked_by
        )

    @staticmethod
    def _calc_checksum(data):
        txt = json.dumps(data, sort_keys=True, separators=(',', ':')).encode()
        return hashlib.sha256(txt).hexdigest()

    def create_revision(self, new_ssr_version=None, revision_reason=''):
        """Create a new revision (parent‑child chain)."""
        if not self.is_locked:
            raise ValidationError('Only locked estimates may be revised')
        with transaction.atomic():
            new_est = ProjectEstimate.objects.create(
                tenant=self.tenant,
                estimate_number=self.estimate_number,
                version=self.version + 1,
                title=self.title,
                location=self.location,
                department=self.department,
                estimate_type=self.estimate_type,
                funding_source=self.funding_source,
                scheme=self.scheme,
                parent_version=self,
                ssr_version=new_ssr_version or self.ssr_version,
                status='draft',
                created_by=self.locked_by,
            )
            # Copy BOQ items
            for boq_item in self.boq_items.all():
                boq_item.clone_to_estimate(new_est)
            return new_est

    def verify_integrity(self):
        """Run full integrity checks for locked estimates."""
        if not self.is_locked:
            return True, "Estimate is not locked"
        # SSR snapshot integrity
        cur = self._calc_checksum(self.ssr_snapshot)
        ssr_ok = cur == self.ssr_checksum
        # BOQ & financial snapshots
        boq_ok = all(s.verify_integrity() for s in self.boq_snapshots.all())
        fin_ok = all(s.verify_integrity() for s in self.financial_snapshots.all())
        return ssr_ok and boq_ok and fin_ok, "All snapshots verified"

class BOQItem(models.Model):
    """Item belonging to an estimate – may link to SSR."""
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    estimate = models.ForeignKey('ProjectEstimate', on_delete=models.CASCADE,
                               related_name='boq_items')
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    # SSR linkage
    ssr_item = models.ForeignKey('ssr.SSRItem', null=True, blank=True,
                                 on_delete=models.PROTECT,
                                 related_name='boq_links')
    is_ssr_based = models.BooleanField(default=True)

    # Core fields
    item_number = models.CharField(max_length=50)
    description = models.TextField()
    unit = models.CharField(max_length=50)
    rate = models.DecimalField(max_digits=15, decimal_places=2)
    quantity = models.DecimalField(max_digits=15, decimal_places=3,
                                  validators=[MinValueValidator(Decimal('0.001'))])
    total_amount = models.DecimalField(max_digits=20, decimal_places=2)

    # Rate breakdown (captured at approval time)
    labour_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    material_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    machinery_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    original_ssr_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)

    # Immutable flag
    is_rate_locked = models.BooleanField(default=False)
    remarks = models.TextField(blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=('tenant','estimate')),
            models.Index(fields=('tenant','ssr_item')),
        ]

    def clean(self):
        """Validate business rules before save."""
        from apps.core.validators import (
            validate_rate,
            validate_quantity,
            validate_positive_decimal,
            validate_amount_consistency,
        )

        validate_rate(self.rate, "rate")
        validate_quantity(self.quantity, "quantity")
        validate_positive_decimal(self.total_amount, "total_amount")

        # Verify rate × quantity ≈ total_amount
        if self.rate and self.quantity and self.total_amount:
            validate_amount_consistency(
                self.rate, self.quantity, self.total_amount
            )

    def save(self, *args, **kwargs):
        self.clean()  # Enforce validation on every save
        if not self.original_ssr_rate and self.ssr_item and self.ssr_item.rate:
            self.original_ssr_rate = self.ssr_item.rate
        if self.estimate.is_locked and self.pk:
            old = BOQItem.objects.get(pk=self.pk)
            if old.rate != self.rate:
                raise ValidationError('Rate cannot be edited on locked estimate

... TRUNCATED. Original file length: 23832 characters ...
```

### File: `backend/apps/estimator/serializers.py`

```python
from rest_framework import serializers
from apps.estimator.models import (
    ProjectEstimate, BOQItem, QuantityCalculation,
    RateAnalysis, EstimateDocument, RevisionRequest, RevisionAudit,
)


class BOQItemSerializer(serializers.ModelSerializer):
    """Serializer that matches the ACTUAL BOQItem model fields."""

    ssr_item_code = serializers.CharField(
        source="ssr_item.item_code", read_only=True, default=None
    )

    class Meta:
        model = BOQItem
        fields = [
            "id",
            "uuid",
            "item_number",
            "description",
            "unit",
            "rate",
            "quantity",
            "total_amount",
            "is_ssr_based",
            "ssr_item",
            "ssr_item_code",
            "labour_rate",
            "material_rate",
            "machinery_rate",
            "original_ssr_rate",
            "is_rate_locked",
            "remarks",
            "metadata",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id", "uuid", "total_amount", "original_ssr_rate",
        ]


class QuantityCalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuantityCalculation
        fields = "__all__"


class RateAnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = RateAnalysis
        fields = "__all__"


class EstimateDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstimateDocument
        fields = "__all__"


class ProjectEstimateSerializer(serializers.ModelSerializer):
    boq_items = BOQItemSerializer(many=True, read_only=True)
    status_display = serializers.CharField(
        source="get_status_display", read_only=True
    )
    ssr_version_name = serializers.CharField(
        source="ssr_version.name", read_only=True
    )
    created_by_name = serializers.CharField(
        source="created_by.username", read_only=True, default=None
    )

    class Meta:
        model = ProjectEstimate
        fields = [
            "id",
            "uuid",
            "estimate_number",
            "version",
            "title",
            "location",
            "department",
            "estimate_type",
            "funding_source",
            "scheme",
            "total_amount",
            "labour_cess",
            "gst",
            "contingency",
            "royalty",
            "other_charges",
            "net_amount",
            "status",
            "status_display",
            "is_locked",
            "ssr_version",
            "ssr_version_name",
            "created_by_name",
            "boq_items",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id", "uuid", "estimate_number", "version",
            "total_amount", "net_amount",
        ]


class ProjectEstimateCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectEstimate
        fields = [
            "title", "location", "department", "estimate_type",
            "funding_source", "scheme", "ssr_version",
        ]


class BOQItemCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = BOQItem
        fields = [
            "item_number", "description", "unit", "rate", "quantity",
            "is_ssr_based", "ssr_item", "remarks",
        ]


class RevisionRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = RevisionRequest
        fields = "__all__"
        read_only_fields = ["tenant", "requested_by"]

```

### File: `backend/apps/integration/models.py`

```python
from django.db import models
from django.db.models import JSONField as DjangoJSONField
from django.utils import timezone

class TenderExport(models.Model):
    """Tender export tracking"""
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    estimate = models.ForeignKey('estimator.ProjectEstimate', on_delete=models.CASCADE,
                               related_name='tender_exports')
    
    export_data = DjangoJSONField(default=dict)
    external_reference = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=20, choices=[
        ('pending', 'Pending'),
        ('exported', 'Exported'),
        ('failed', 'Failed'),
        ('synced', 'Synced')
    ], default='pending')
    
    exported_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True)
    exported_at = models.DateTimeField(auto_now_add=True)
    synced_at = models.DateTimeField(null=True, blank=True)

class GovernmentSubmission(models.Model):
    """Government submission tracking"""
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    estimate = models.ForeignKey('estimator.ProjectEstimate', on_delete=models.CASCADE,
                               related_name='government_submissions')
    
    submission_data = DjangoJSONField(default=dict)
    portal_reference = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=20, choices=[
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('under_review', 'Under Review')
    ], default='draft')
    
    submitted_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    approved_at = models.DateTimeField(null=True, blank=True)

```

### File: `backend/apps/projects/models.py`

```python
from django.db import models


class Project(models.Model):
    tenant = models.ForeignKey(
        "core.Client", on_delete=models.CASCADE, related_name="projects"
    )
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "projects_project"

```

### File: `backend/apps/ssr/models.py`

```python
from django.db import models, transaction
from django.core.exceptions import ValidationError
from django.db.models import JSONField as DjangoJSONField
from django.utils import timezone
import uuid
import hashlib
import json

# PostgreSQL-only imports — guarded
try:
    from django.contrib.postgres.search import SearchVectorField
    from django.contrib.postgres.indexes import GinIndex
    _HAS_POSTGRES = True
except ImportError:
    _HAS_POSTGRES = False


from apps.core.models import ProtectedDeleteManager


class SSRSourceFile(models.Model):
    """Uploaded SSR source file (Excel or PDF)."""
    FILE_TYPES = [("excel", "Excel"), ("pdf", "PDF")]
    UPLOAD_STATUS = [
        ("pending", "Pending"), ("processing", "Processing"),
        ("completed", "Completed"), ("failed", "Failed"),
    ]

    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    file_name = models.CharField(max_length=255)
    file_type = models.CharField(max_length=10, choices=FILE_TYPES)
    file_size = models.BigIntegerField()
    file_path = models.FileField(upload_to="ssr/sources/")
    
    file_checksum = models.CharField(
        max_length=64,
        db_index=True,
        blank=True,
        default="",
        help_text="SHA-256 checksum for duplicate detection",
    )

    total_pages = models.IntegerField(null=True, blank=True)
    has_ocr = models.BooleanField(default=False)
    ocr_confidence = models.FloatField(null=True, blank=True)

    upload_status = models.CharField(
        max_length=20, choices=UPLOAD_STATUS, default="pending"
    )
    uploaded_by = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL, null=True
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)
    processed_at = models.DateTimeField(null=True, blank=True)

    metadata = DjangoJSONField(default=dict, blank=True)

    class Meta:
        db_table = "ssr_source_file"
        indexes = [
            models.Index(fields=["tenant", "upload_status"]),
            models.Index(fields=["tenant", "file_checksum"]),
        ]
        # FIX: Prevent duplicate file uploads per tenant
        # Empty checksums (not yet computed) are excluded via condition
        constraints = [
            models.UniqueConstraint(
                fields=["tenant", "file_checksum"],
                name="unique_file_checksum_per_tenant",
                condition=~models.Q(file_checksum=""),
            ),
        ]

    def __str__(self):
        return self.file_name


class SSRVersion(models.Model):
    """Governed SSR version with immutable snapshots."""
    VERSION_STATUS = [
        ("draft", "Draft"), ("under_review", "Under Review"),
        ("active", "Active"), ("archived", "Archived"),
        ("superseded", "Superseded"), ("rejected", "Rejected"),
    ]

    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    name = models.CharField(max_length=200)
    version_number = models.CharField(max_length=50)
    version_code = models.CharField(max_length=100, unique=True)

    effective_from = models.DateField(null=True, blank=True)
    effective_to = models.DateField(null=True, blank=True)

    department = models.CharField(max_length=200)
    region = models.CharField(max_length=200, blank=True)
    schedule_type = models.CharField(max_length=50, choices=[
        ("ssr", "State Schedule of Rates"),
        ("csr", "Central Schedule of Rates"),
        ("mjp", "MJP Schedule"),
        ("departmental", "Departmental Schedule"),
        ("custom", "Custom"),
    ])

    status = models.CharField(
        max_length=20, choices=VERSION_STATUS, default="draft"
    )
    is_latest = models.BooleanField(default=False)
    is_default = models.BooleanField(default=False)
    base_version = models.ForeignKey(
        "self", on_delete=models.SET_NULL,
        null=True, blank=True, related_name="revisions",
    )

    government_order_no = models.CharField(max_length=100, blank=True)
    order_date = models.DateField(null=True, blank=True)
    validity_period = models.IntegerField(null=True, blank=True)

    total_items = models.IntegerField(default=0)
    checksum = models.CharField(max_length=64, blank=True)
    snapshot_data = DjangoJSONField(default=dict)
    schema_version = models.CharField(max_length=20, default="1.2")

    uploaded_by = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL,
        null=True, related_name="uploaded_ssr_versions",
    )
    reviewed_by = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL,
        null=True, related_name="reviewed_ssr_versions",
    )
    approved_by = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL,
        null=True, related_name="approved_ssr_versions",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    activated_at = models.DateTimeField(null=True, blank=True)
    archived_at = models.DateTimeField(null=True, blank=True)

    # FIX: Use protected manager
    objects = ProtectedDeleteManager()

    class Meta:
        db_table = "ssr_version"
        unique_together = ("tenant", "version_code")
        indexes = [
            models.Index(fields=["tenant", "schedule_type", "department", "status"]),
            models.Index(fields=["effective_from", "effective_to"]),
            models.Index(fields=["uuid"]),
        ]
        ordering = ["-effective_from", "-version_number"]

    def clean(self):
        """Prevent overlapping effective dates for the same scope."""
        from datetime import date
        if not self.effective_from:
            return

        overlaps = SSRVersion.objects.filter(
            tenant=self.tenant,
            schedule_type=self.schedule_type,
            department=self.department,
            region=self.region,
        ).exclude(pk=self.pk)

        for other in overlaps:
            start_a = self.effective_from
            end_a = self.effective_to or date(9999, 12, 31)
            start_b = other.effective_from
            end_b = other.effective_to or date(9999, 12, 31)

            if start_a <= end_b and end_a >= start_b:
                raise ValidationError(
                    f"Date overlap with version '{other.name}' "
                    f"({other.effective_from} to {other.effective_to or 'Future'})."
                )

    def save(self, *args, **kwargs):
        self.clean()
        # Enforce version_code auto-generation
        if not self.version_code:
            base = f"{self.schedule_type}_{self.version_number}_{self.department}_{self.region}"
            self.version_code = base.lower().replace(" ", "_").replace("/", "_")

        # ── IMMUTABILITY: Prevent modification of active/archived versions ──
        if self.pk:
            try:
                original = SSRVersion.objects.get(pk=self.pk)
                if original.status in ("active", "archived", "superseded"):
                    # Only allow status changes, not data changes
                    immutable_fields = [
                        'name', 'version_number', 'version_code',
                        'effective_from', 'effective_to',
                        'department', 'region', 'schedule_type',
                        'government_order_no', 'order_date',
                        'checksum', 'snapshot_data',
                    ]
                    for field in immutable_fields:
                        if getattr(self, field) != getattr(original, field):
                            raise ValidationError(
                                f"Cannot modify '{field}' on {original.status} "
                                f"SSR version. Create a new revision instead."
                            )
            except SSRVersion.DoesNotExist:
                pass  # New object

        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        """
        Prevent deletion of active/archived/superseded versions.
        Only draft/rejected versions can be deleted.
        """
        if self.status in ("active", "archived", "superseded"):
            raise ValidationError(
                f"Cannot delete SSR version in '{self.status}' status. "
                f"Version '{self.name}' is locked and referenced by estimates."
            )
        
        # Also check if any estimates reference this version
        if self.estimates.exists():
            raise ValidationError(
                f"Cannot delete SSR version '{self.name}': "
                f"it is referenced by {self.estimates.count()} estimate(s)."
            )
        
        return super().delete(*args, **kwargs)

    @classmethod
    def bulk_delete_guard(cls, queryset):
        """
        Safety check for bulk delete operations.
        Call before queryset.delete().
        """
        protected = queryset.filter(
            status__in=("active", "archived", "superseded")
        )
        if protected.exists():
            count = protected.count()
            raise ValidationError(
                f"Cannot bulk-delete: {count} version(s) are in "
                f"active/archived/superseded status and cannot be removed."
            )

    def activate(self, user):
        """Activate this version — race-condition safe."""
        with transaction.atomic():
            self._ensure_single_active_safe()
            SSRVersion.objects.select_for_update().filter(
                tenant=self.tenant, schedule_type=self.schedule_type,
                department=self.department, region=self.region, status="active",
            ).exclude(pk=self.pk).update(
                status="archived", is_latest=False, is_default=False, archived_at=timezone.now(),
            )
            self._create_snapshot()
            self.status = "active"
            self.is_latest = True
            self.is_default = True
            self.approved_by = user
            self.activated_at = timezone.now()
            self.save()

    def _ensure_single_active_safe(self):
        conflict = SSRVersion.objects.select_for_update().filter(
            tenant=self.tenant, schedule_type=self.schedule_type,
            department=self.department, region=self.region, status="active",
        ).exclude(pk=self.pk)
        if conflict.exists():
            raise ValidationError(f"Only one active {self.schedule_type} version allowed for {self.department}/{self.region}")

    def _create_snapshot(self):
        items = self.items.all()
        snapshot = {
            "metadata": {
                "uuid": str(self.uuid), "name": self.name, "number": self.version_number,
                "effective_from": self.effective_from.isoformat() if self.effective_from else None,
                "effective_to": self.effective_to.isoformat() if self.effective_to else None,
                "department": self.department, "region": self.region,
                "schedule_type": self.schedule_type, "total_items": items.count(),
                "created_at": timezone.now().isoformat(), "schema_version": self.schema_version,
            },
            "items": [self._serialize_item(it) for it in items],
        }
        self.snapshot_data = snapshot
        self.checksum = self._calc_checksum(snapshot)
        self.total_items = items.count()
        self.save(update_fields=("snapshot_data", "checksum", "total_items"))

    @staticmethod
    def _serialize_item(item):
        return {
            "uuid": str(item.uuid), "item_code": item.item_code, "description": item.description,
            "unit": item.unit, "rates": {
                "total": float(item.rate) if item.rate else None,
                "labour": float(item.labour_rate) if item.labour_rate else None,
                "material": float(item.material_rate) if item.material_rate else None,
                "machinery": float(item.machinery_rate) if item.machinery_rate else None,
            },
            "categorization": {"category": item.category, "chapter": item.chapter, "subchapter": item.subchapter},
        }

    @staticmethod
    def _calc_checksum(data):
        txt = json.dumps(data, sort_keys=True, separators=(",", ":")).encode()
        return hashlib.sha256(txt).hexdigest()

    def verify_integrity(self):
        if not self.snapshot_data: return False, "Missing snapshot data"
        cur = self._calc_checksum(self.snapshot_data)
        return cur == self.checksum, cur


class SSRItem(models.Model):
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    version = models.ForeignKey(SSRVersion, on_delete=models.CASCADE, related_name="items")
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    item_code = models.CharField(max_length=100, db_index=True)
    description = models.TextField()
    unit = models.CharField(max_length=50)
    rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    labour_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    material_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    machinery_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    category = models.CharField(max_length=200, blank=True, db_index=True)
    chapter = models.CharField(max_length=200, blank=True, db_index=True)
    subchapter = models.CharField(max_length=200, blank=True)
    source_file = models.ForeignKey(SSRSourceFile, on_delete=models.SET_NULL, null=True, blank=True)
    sheet = models.ForeignKey("SSRSheet", on_delete=models.SET_NULL, null=True, blank=True)
    page = models.ForeignKey("SSRMarkdownPage", on_delete=models.SET_NULL, null=True, blank=True)
    confidence = models.FloatField(default=1.0)
    created_by = models.ForeignKey("user.User", on_delete=models.SET_NULL, null=True, blank=True)
    raw_row_data = DjangoJSONField(default=dict, blank=True)
    normalized_data = DjangoJSONField(default=dict, blank=True)
    metadata_json = DjangoJSONField(default=dict, blank=True)
    is_validated = models.BooleanField(default=False)
    validation_errors = DjangoJSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # FIX: Use protected manager
    objects = ProtectedDeleteManager()

    class Meta:
        db_table = "ssr_item"
        unique_together = ("tenant", "version", "item_code")
        indexes = [
            models.Index(fields=["tenant", "version", "item_code"]),
            models.Index(fields=["item_code"]), models.Index(fields=["category"]),
            models.Index(fields=["chapter"]), models.Index(fields=["is_validated"]),
        ]

    def save(self, *args, **kwargs):
        # ── IMMUTABILITY: Prevent editing items on active versions ──
        if self.version_id and self.pk:
            # Check if the version is active
            if self.version.status in ("active", "archived", "superseded"):
                # Allow only new items (no pk) or updates to validation fields
                # Block changes to rate, description, etc.
                try:
                    original = SSRItem.objects.get(pk=self.pk)
                    protected_fields = [
                        'item_code', 'description', 'unit',
                        'rate', 'labour_rate', 'material_rate', 'machinery_rate',
                        'category', 'chapter', 'subchapter',
                    ]
                    for field in protected_fields:
                        if getattr(self, field) != getattr(original, field):
                            raise ValidationError(
                                f"Cannot modify '{field}' on item in "
                                f"{self.version.status} SSR version "
                                f"'{self.version.name}'. Create a new version."
                            )
                except SSRItem.DoesN

... TRUNCATED. Original file length: 38272 characters ...
```

### File: `backend/apps/ssr/serializers.py`

```python
from rest_framework import serializers
from apps.ssr.models import (
    SSRSourceFile, SSRIngestionTask, SSRMarkdownPage,
    SSRItemStaging, SSRVersion, SSRItem,
    SSRSheet, SSRTableBlock, SSRRow, SSRCell,
    SSRExtractedTable, SSRFileDataset, SSRTableGroup, SSRNormalizedTableRow,
    SSRCanonicalTable, SSRHeaderGroup, SSRCanonicalRow
)

class SSRCanonicalTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRCanonicalTable
        fields = [
            'id', 'dataset', 'name', 'table_type', 
            'canonical_schema', 'column_map', 'confidence', 'created_at'
        ]

class SSRHeaderGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRHeaderGroup
        fields = [
            'id', 'canonical_table', 'source_sheet_name', 'source_table_index',
            'header_rows', 'flattened_headers', 'normalized_header_map',
            'header_signature', 'confidence', 'created_at'
        ]

class SSRCanonicalRowSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRCanonicalRow
        fields = [
            'id', 'dataset', 'canonical_table', 'header_group',
            'source_sheet_name', 'source_table_index', 'source_row_index',
            'item_no', 'description', 'unit', 'rate', 'quantity',
            'raw_row_data', 'normalized_data', 'row_signature', 'row_hash',
            'created_at'
        ]

class SSRSourceFileSerializer(serializers.ModelSerializer):
    # Tenant is injected by the viewset mixin, no need to require it from frontend
    tenant = serializers.PrimaryKeyRelatedField(read_only=True)
    
    class Meta:
        model = SSRSourceFile
        fields = '__all__'
        read_only_fields = ['upload_status', 'uploaded_by', 'uploaded_at', 'processed_at']
        extra_kwargs = {
            'file_name': {'required': False, 'allow_null': True, 'allow_blank': True},
            'file_type': {'required': False, 'allow_null': True, 'allow_blank': True},
            'file_size': {'required': False, 'allow_null': True},
        }

    def validate(self, data):
        # Extract file from file_path (the actual FileField)
        file_obj = data.get('file_path')
        
        if file_obj:
            # Infer file_name if missing
            if not data.get('file_name'):
                data['file_name'] = file_obj.name
            
            # Infer file_size if missing
            if not data.get('file_size'):
                data['file_size'] = file_obj.size
                
            # Infer file_type if missing
            if not data.get('file_type'):
                ext = file_obj.name.split('.')[-1].lower()
                if ext in ['xlsx', 'xls']:
                    data['file_type'] = 'excel'
                elif ext == 'pdf':
                    data['file_type'] = 'pdf'
                else:
                    raise serializers.ValidationError({"file_path": "Unsupported file type. Use Excel or PDF."})

        # Handle extra metadata from frontend
        metadata = data.get('metadata', {})
        for field in ['schedule_type', 'department', 'region', 'version_number', 'effective_from']:
            if field in self.initial_data:
                metadata[field] = self.initial_data[field]
        
        data['metadata'] = metadata
        
        return data

class SSRSourceFileDetailSerializer(serializers.ModelSerializer):
    upload_status_display = serializers.CharField(source='get_upload_status_display', read_only=True)
    file_type_display = serializers.CharField(source='get_file_type_display', read_only=True)
    
    class Meta:
        model = SSRSourceFile
        fields = [
            'id', 'file_name', 'file_type', 'file_type_display', 'file_size',
            'total_pages', 'has_ocr', 'ocr_confidence', 'upload_status',
            'upload_status_display', 'uploaded_by', 'uploaded_at', 'processed_at',
            'metadata'
        ]

class SSRSheetSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRSheet
        fields = [
            'id', 'sheet_name', 'sheet_index', 'max_row', 'max_column',
            'has_merged_cells', 'title_rows', 'header_rows', 'data_rows',
            'footer_rows', 'merged_cells', 'metadata', 'created_at'
        ]

class SSRMarkdownPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRMarkdownPage
        fields = '__all__'

class SSRMarkdownPageDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRMarkdownPage
        fields = [
            'id', 'page_number', 'markdown_content', 'text_content',
            'layout_data', 'table_data', 'page_image', 'ocr_confidence',
            'has_table', 'is_continuation', 'created_at', 'updated_at'
        ]

class SSRTableBlockSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRTableBlock
        fields = [
            'metadata', 'created_at'
        ]

class SSRExtractedTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRExtractedTable
        fields = [
            'id', 'table_index', 'page_number', 'markdown_page', 'title', 'headers', 'rows',
            'raw_markdown', 'row_count', 'column_count', 'confidence',
            'detected_table_type', 'metadata', 'created_at'
        ]

class SSRFileDatasetSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    source_file_name = serializers.CharField(source='source_file.file_name', read_only=True)
    
    class Meta:
        model = SSRFileDataset
        fields = [
            'id', 'source_file', 'source_file_name', 'name', 'description', 
            'status', 'status_display', 'total_tables', 'total_groups', 
            'total_rows', 'schema_catalog', 'ai_summary', 'metadata', 
            'created_by', 'created_at', 'updated_at'
        ]

class SSRTableGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRTableGroup
        fields = [
            'id', 'dataset', 'group_key', 'display_name', 'detected_table_type',
            'canonical_headers', 'header_aliases', 'table_count', 'row_count',
            'confidence', 'ai_reasoning', 'metadata', 'created_at'
        ]

class SSRNormalizedTableRowSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRNormalizedTableRow
        fields = [
            'id', 'dataset', 'table_group', 'page_number', 'table_index', 
            'row_index', 'row_data', 'raw_row_data', 'item_no', 'description', 
            'unit', 'rate', 'confidence', 'validation_errors', 'created_at'
        ]

class SSRRowSerializer(serializers.ModelSerializer):
    cells = serializers.SerializerMethodField()
    
    class Meta:
        model = SSRRow
        fields = [
            'id', 'row_index', 'row_type', 'cells', 'raw_data',
            'metadata', 'created_at'
        ]
    
    def get_cells(self, obj):
        cells = SSRCell.objects.filter(row=obj).order_by('column_index')
        return SSRCellSerializer(cells, many=True).data

class SSRCellSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRCell
        fields = [
            'id', 'cell_index', 'column_index', 'value', 'data_type',
            'is_merged', 'merge_range', 'styles', 'confidence',
            'metadata', 'created_at'
        ]

class SSRIngestionTaskSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    task_type_display = serializers.CharField(source='get_task_type_display', read_only=True)
    
    class Meta:
        model = SSRIngestionTask
        fields = [
            'id', 'task_type', 'task_type_display', 'status', 'status_display',
            'file_name', 'total_items', 'processed_items', 'valid_items',
            'invalid_items', 'options', 'error_log', 'logs', 'result_summary',
            'started_at', 'completed_at', 'created_at'
        ]

class SSRItemStagingSerializer(serializers.ModelSerializer):
    source_file_name = serializers.CharField(source='source_file.file_name', read_only=True)
    sheet_name = serializers.SerializerMethodField()
    page_number = serializers.SerializerMethodField()
    
    class Meta:
        model = SSRItemStaging
        fields = [
            'id', 'item_code', 'description', 'unit', 'rate', 'labour_rate',
            'material_rate', 'machinery_rate', 'category', 'chapter', 'subchapter',
            'raw_row_data', 'normalized_data', 'metadata_json', 'confidence',
            'review_status', 'validation_errors', 'ai_corrections',
            'source_file_name', 'sheet_name', 'page_number', 'created_at', 'updated_at'
        ]

    def get_page_number(self, obj):
        return obj.page.page_number if getattr(obj, "page", None) else None

    def get_sheet_name(self, obj):
        return obj.sheet.sheet_name if getattr(obj, "sheet", None) else None

class SSRVersionSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    schedule_type_display = serializers.CharField(source='get_schedule_type_display', read_only=True)
    uploaded_by_name = serializers.CharField(source='uploaded_by.username', read_only=True)
    approved_by_name = serializers.CharField(source='approved_by.username', read_only=True)
    
    class Meta:
        model = SSRVersion
        fields = [
            'id', 'uuid', 'name', 'version_number', 'version_code',
            'effective_from', 'effective_to', 'department', 'region',
            'schedule_type', 'schedule_type_display', 'status', 'status_display',
            'is_latest', 'is_default', 'government_order_no', 'order_date',
            'validity_period', 'total_items', 'checksum', 'schema_version',
            'uploaded_by', 'uploaded_by_name', 'approved_by', 'approved_by_name',
            'created_at', 'updated_at', 'activated_at', 'archived_at'
        ]
        read_only_fields = ['uuid', 'version_code', 'checksum', 'total_items']

class SSRItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRItem
        fields = [
            'id', 'uuid', 'item_code', 'description', 'unit', 'rate',
            'labour_rate', 'material_rate', 'machinery_rate',
            'category', 'chapter', 'subchapter', 'metadata_json',
            'is_validated', 'validation_errors', 'created_at', 'updated_at'
        ]
        read_only_fields = ['uuid', 'is_validated', 'validation_errors']

```

### File: `backend/apps/tenant/models.py`

```python
"""
apps/tenant/models.py — Compatibility shim ONLY.

This module re-exports core.Client as Tenant so that legacy imports
like `from apps.tenant.models import Tenant` still work.

CRITICAL: This module must NOT define any concrete Django models.
All real models live in apps.core.models. The apps.tenant app
exists only for backward-compatible import paths.
"""

from apps.core.models import Client as Tenant  # noqa: F401
from apps.core.models import Domain            # noqa: F401

__all__ = ["Tenant", "Domain"]

```

### File: `backend/apps/tender/admin.py`

```python
from django.contrib import admin

# Register your models here.

```

### File: `backend/apps/tender/models.py`

```python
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

```

### File: `backend/apps/tender/serializers.py`

```python
from rest_framework import serializers
from apps.tender.models import (
    Tender, TenderItem, Contractor, Bid, BidItem, ComparativeStatement, WorkOrder
)

class TenderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = TenderItem
        fields = '__all__'

class TenderSerializer(serializers.ModelSerializer):
    items = TenderItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = Tender
        fields = '__all__'

class ContractorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contractor
        fields = '__all__'

class BidItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = BidItem
        fields = '__all__'

class BidSerializer(serializers.ModelSerializer):
    items = BidItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = Bid
        fields = '__all__'

class ComparativeStatementSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComparativeStatement
        fields = '__all__'

class WorkOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkOrder
        fields = '__all__'

class TenderCreateFromEstimateSerializer(serializers.Serializer):
    estimate_id = serializers.IntegerField()
    tender_number = serializers.CharField(max_length=100)
    title = serializers.CharField(max_length=255)
    work_description = serializers.CharField()


```

### File: `backend/apps/user/models.py`

```python
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ("ADMIN", "Administrator"),
        ("CE", "Chief Engineer"),
        ("SE", "Superintending Engineer"),
        ("EE", "Executive Engineer"),
        ("AE", "Assistant Engineer"),
        ("JE", "Junior Engineer"),
        ("CONTRACTOR", "Contractor"),
        ("VIEWER", "Viewer"),
    ]

    tenant = models.ForeignKey(
        "core.Client",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="users",
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="AE")
    department = models.CharField(max_length=200, blank=True)
    phone = models.CharField(max_length=20, blank=True)

    class Meta:
        db_table = "user_user"

    @property
    def is_admin(self):
        return self.role == "ADMIN" or self.is_superuser

    @property
    def can_approve(self):
        return self.role in ("ADMIN", "CE", "SE", "EE")

    @property
    def can_create_estimate(self):
        return self.role in ("ADMIN", "CE", "SE", "EE", "AE")

    @property
    def can_lock_estimate(self):
        return self.role in ("ADMIN", "CE", "SE")

```

### File: `backend/apps/vision/models.py`

```python
from django.db import models


class SiteCapture(models.Model):
    """Visual snapshot of a construction site."""

    SOURCE_CHOICES = [
        ("CCTV", "CCTV Feed"),
        ("DRONE", "Drone Imaging"),
        ("MANUAL", "Mobile Upload"),
    ]

    # FIX: Use projects.Project, NOT estimator.Project
    project = models.ForeignKey(
        "projects.Project", on_delete=models.CASCADE, related_name="captures"
    )
    image = models.ImageField(upload_to="site_captures/")
    source = models.CharField(max_length=10, choices=SOURCE_CHOICES, default="MANUAL")
    captured_at = models.DateTimeField(auto_now_add=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    # Tenant FK required for isolation
    tenant = models.ForeignKey(
        "core.Client", on_delete=models.CASCADE, related_name="site_captures"
    )

    def __str__(self):
        return f"{self.project.name} - {self.source} - {self.captured_at}"


class VisionAnalysis(models.Model):
    """AI insights extracted from a SiteCapture."""

    capture = models.OneToOneField(
        SiteCapture, on_delete=models.CASCADE, related_name="analysis"
    )
    safety_violations = models.JSONField(default=list)
    progress_data = models.JSONField(default=dict)
    raw_description = models.TextField(blank=True)
    analyzed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analysis for {self.capture}"

```

### File: `backend/apps/workflow/admin.py`

```python
from django.contrib import admin

# Register your models here.

```

### File: `backend/apps/workflow/models.py`

```python
from django.db import models
from django.db.models import JSONField as DjangoJSONField
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType

class ApprovalWorkflow(models.Model):
    WORKFLOW_TYPES = [
        ('proposal', 'Proposal'),
        ('estimate', 'Estimate'),
        ('tender', 'Tender'),
        ('ra_bill', 'RA Bill'),
        ('closure', 'Project Closure')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    workflow_type = models.CharField(max_length=50, choices=WORKFLOW_TYPES)
    department = models.CharField(max_length=200)
    project_type = models.CharField(max_length=200)
    
    # Approval thresholds
    min_amount = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    max_amount = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    
    # Hierarchy
    approval_steps = DjangoJSONField(default=list)  # List of role sequences
    escalation_rules = DjangoJSONField(default=dict)
    auto_approval_days = models.IntegerField(null=True, blank=True)
    
    # Status
    is_active = models.BooleanField(default=True)
    metadata = DjangoJSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['tenant', 'name']
        indexes = [
            models.Index(fields=['tenant', 'workflow_type']),
            models.Index(fields=['tenant', 'department']),
        ]

class ApprovalInstance(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('escalated', 'Escalated'),
        ('returned', 'Returned for Revision')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    workflow = models.ForeignKey('ApprovalWorkflow', on_delete=models.PROTECT)
    
    # Reference to the object being approved
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')
    
    # Current state
    current_step = models.IntegerField(default=0)
    current_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    current_approver = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True)
    
    # Timeline
    submitted_at = models.DateTimeField(auto_now_add=True)
    last_action_at = models.DateTimeField(auto_now=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    # Metadata
    remarks = models.TextField(blank=True)
    audit_log = DjangoJSONField(default=list, blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'content_type', 'object_id']),
            models.Index(fields=['tenant', 'current_status']),
            models.Index(fields=['current_approver']),
        ]

class ApprovalStep(models.Model):
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    approval_instance = models.ForeignKey('ApprovalInstance', on_delete=models.CASCADE, related_name='steps')
    
    step_number = models.IntegerField()
    approver_role = models.CharField(max_length=100)
    approver_user = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True)
    
    # Decision
    status = models.CharField(max_length=20, choices=ApprovalInstance.STATUS_CHOICES, default='pending')
    decision_date = models.DateTimeField(null=True, blank=True)
    remarks = models.TextField(blank=True)
    
    # Escalation
    escalated_to = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='escalated_steps')
    escalation_reason = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['tenant', 'approval_instance', 'step_number']
        indexes = [
            models.Index(fields=['tenant', 'approver_user']),
            models.Index(fields=['status']),
        ]

class AuditTrail(models.Model):
    ACTION_CHOICES = [
        ('create', 'Create'),
        ('update', 'Update'),
        ('submit', 'Submit'),
        ('approve', 'Approve'),
        ('reject', 'Reject'),
        ('return', 'Return'),
        ('escalate', 'Escalate'),
        ('comment', 'Comment')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    user = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True)
    
    # Reference to the object
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')
    
    # Action details
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    action_date = models.DateTimeField(auto_now_add=True)
    remarks = models.TextField(blank=True)
    
    # Changes
    before_state = DjangoJSONField(default=dict, blank=True)
    after_state = DjangoJSONField(default=dict, blank=True)
    changes = DjangoJSONField(default=dict, blank=True)
    
    # Context
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'content_type', 'object_id']),
            models.Index(fields=['action_date']),
            models.Index(fields=['user']),
        ]

class Notification(models.Model):
    NOTIFICATION_TYPES = [
        ('approval', 'Approval Required'),
        ('reminder', 'Reminder'),
        ('status', 'Status Update'),
        ('comment', 'New Comment'),
        ('escalation', 'Escalation')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    user = models.ForeignKey('user.User', on_delete=models.CASCADE)
    
    notification_type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES)
    title = models.CharField(max_length=500)
    message = models.TextField()
    
    # Reference to related object
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, null=True, blank=True)
    object_id = models.PositiveIntegerField(null=True, blank=True)
    content_object = GenericForeignKey('content_type', 'object_id')
    
    # Status
    is_read = models.BooleanField(default=False)
    is_archived = models.BooleanField(default=False)
    priority = models.IntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    
    # Action
    action_url = models.CharField(max_length=500, blank=True)
    action_label = models.CharField(max_length=100, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    read_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'user', 'is_read']),
            models.Index(fields=['created_at']),
        ]

```

### File: `backend/apps/workflow/serializers.py`

```python
from rest_framework import serializers
from apps.workflow.models import (
    ApprovalWorkflow, ApprovalInstance, ApprovalStep, AuditTrail, Notification
)

class ApprovalStepSerializer(serializers.ModelSerializer):
    approver_user_name = serializers.CharField(source='approver_user.username', read_only=True)
    
    class Meta:
        model = ApprovalStep
        fields = [
            'id', 'step_number', 'approver_role', 'approver_user',
            'approver_user_name', 'status', 'decision_date', 'remarks'
        ]

class ApprovalInstanceSerializer(serializers.ModelSerializer):
    steps = ApprovalStepSerializer(many=True, read_only=True)
    content_type_name = serializers.CharField(source='content_type.model', read_only=True)
    workflow_name = serializers.CharField(source='workflow.name', read_only=True)
    
    class Meta:
        model = ApprovalInstance
        fields = [
            'id', 'workflow', 'workflow_name', 'content_type', 'content_type_name',
            'object_id', 'current_step', 'current_status', 'current_approver',
            'submitted_at', 'last_action_at', 'completed_at', 'remarks',
            'steps'
        ]

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = [
            'id', 'notification_type', 'title', 'message', 'is_read',
            'priority', 'created_at'
        ]

class ApprovalWorkflowSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApprovalWorkflow
        fields = '__all__'

```
