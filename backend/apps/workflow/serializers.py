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
