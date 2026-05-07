from django.db import transaction
from django.contrib.contenttypes.models import ContentType
from django.utils import timezone
from apps.workflow.models import (
    ApprovalWorkflow, ApprovalInstance, ApprovalStep, AuditTrail, Notification
)
from apps.user.models import User
import logging

logger = logging.getLogger(__name__)

class WorkflowService:
    
    def get_appropriate_workflow(self, tenant, workflow_type, amount=None, department=None):
        """Get the appropriate workflow based on criteria"""
        workflows = ApprovalWorkflow.objects.filter(
            tenant=tenant,
            workflow_type=workflow_type,
            is_active=True
        )
        
        if department:
            workflows = workflows.filter(department=department)
        
        if amount is not None:
            for workflow in workflows:
                if (workflow.min_amount is None or amount >= workflow.min_amount) and \
                   (workflow.max_amount is None or amount <= workflow.max_amount):
                    return workflow
        
        return workflows.first()
    
    @transaction.atomic
    def initiate_approval(self, obj, workflow_type, user, remarks=''):
        """Initiate approval process for an object"""
        tenant = obj.tenant
        content_type = ContentType.objects.get_for_model(obj.__class__)
        
        workflow = self.get_appropriate_workflow(
            tenant, workflow_type, getattr(obj, 'total_amount', getattr(obj, 'net_amount', None))
        )
        
        if not workflow:
            # Fallback or error
            return None
        
        approval_instance = ApprovalInstance.objects.create(
            tenant=tenant,
            workflow=workflow,
            content_type=content_type,
            object_id=obj.id,
            remarks=remarks,
            current_approver=self._get_first_approver(workflow, tenant)
        )
        
        self._create_approval_steps(approval_instance, workflow)
        self._create_audit_trail(obj, user, 'submit', f"Submitted for {workflow_type} approval")
        self._send_notifications(approval_instance)
        
        return approval_instance
    
    def _get_first_approver(self, workflow, tenant):
        """Get the first approver in the workflow"""
        if workflow.approval_steps:
            # Simple implementation: find user with role
            first_step = workflow.approval_steps[0]
            role = first_step.get('approver_role')
            # For demo, return first admin or user
            return User.objects.filter(tenant=tenant).first()
        return None
    
    def _create_approval_steps(self, approval_instance, workflow):
        """Create approval steps from workflow definition."""
        steps = []
        seen_step_numbers = set()  # FIX: Track duplicates within batch

        for step_num, step_config in enumerate(workflow.approval_steps, 1):
            # FIX: Validate step number uniqueness before bulk_create
            if step_num in seen_step_numbers:
                logger.warning(
                    "Duplicate step number %d in workflow %s, skipping",
                    step_num, workflow.id,
                )
                continue
            seen_step_numbers.add(step_num)

            steps.append(ApprovalStep(
                tenant=approval_instance.tenant,
                approval_instance=approval_instance,
                step_number=step_num,
                approver_role=step_config['approver_role'],
                status='pending'
            ))

        ApprovalStep.objects.bulk_create(steps)
    
    def _create_audit_trail(self, obj, user, action, remarks='', changes=None):
        """Create audit trail entry"""
        content_type = ContentType.objects.get_for_model(obj.__class__)
        AuditTrail.objects.create(
            tenant=obj.tenant,
            user=user,
            content_type=content_type,
            object_id=obj.id,
            action=action,
            remarks=remarks,
            changes=changes or {}
        )
    
    def _send_notifications(self, approval_instance):
        """Send notifications to approvers"""
        if approval_instance.current_approver:
            Notification.objects.create(
                tenant=approval_instance.tenant,
                user=approval_instance.current_approver,
                notification_type='approval',
                title=f"Approval Required",
                message=f"Pending approval for {approval_instance.content_type.name}",
                content_type=ContentType.objects.get_for_model(ApprovalInstance),
                object_id=approval_instance.id,
                priority=3
            )
    
    @transaction.atomic
    def process_approval(self, approval_instance, user, decision, remarks=''):
        """Process approval decision"""
        if approval_instance.current_approver != user:
            raise PermissionError("User is not the current approver")
        
        current_step = ApprovalStep.objects.get(
            approval_instance=approval_instance,
            step_number=approval_instance.current_step + 1
        )
        
        current_step.status = decision
        current_step.approver_user = user
        current_step.decision_date = timezone.now()
        current_step.remarks = remarks
        current_step.save()
        
        approval_instance.current_status = decision
        approval_instance.last_action_at = timezone.now()
        
        if decision == 'approved':
            if approval_instance.current_step + 1 < approval_instance.steps.count():
                approval_instance.current_step += 1
                approval_instance.current_approver = self._get_next_approver(approval_instance)
                approval_instance.current_status = 'pending'
            else:
                approval_instance.completed_at = timezone.now()
                approval_instance.current_status = 'approved'
        
        approval_instance.save()
        self._create_audit_trail(approval_instance, user, decision, remarks)
        
        if approval_instance.current_status == 'pending':
            self._send_notifications(approval_instance)
        
        return approval_instance
    
    def _get_next_approver(self, approval_instance):
        """Get the next approver in the workflow"""
        return User.objects.filter(tenant=approval_instance.tenant).first()
