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
