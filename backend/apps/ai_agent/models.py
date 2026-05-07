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
