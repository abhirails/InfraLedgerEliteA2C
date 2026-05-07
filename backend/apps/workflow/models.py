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
