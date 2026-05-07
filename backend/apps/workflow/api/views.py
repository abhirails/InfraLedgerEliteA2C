from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.workflow.models import (
    ApprovalWorkflow,
    ApprovalInstance,
    ApprovalStep,
    Notification,
)
from apps.workflow.serializers import (
    ApprovalWorkflowSerializer,
    ApprovalInstanceSerializer,
    ApprovalStepSerializer,
    NotificationSerializer,
)
from apps.workflow.services.workflow_service import WorkflowService


class ApprovalWorkflowViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = ApprovalWorkflow.objects.all()
    serializer_class = ApprovalWorkflowSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ApprovalWorkflow.objects.filter(tenant=self.get_tenant())


class ApprovalInstanceViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = ApprovalInstance.objects.all()
    serializer_class = ApprovalInstanceSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ApprovalInstance.objects.filter(tenant=self.get_tenant())

    @action(detail=False, methods=["get"])
    def my_approvals(self, request):
        status_filter = request.query_params.get("status", "pending")
        queryset = self.get_queryset().filter(current_approver=request.user)
        if status_filter != "all":
            queryset = queryset.filter(current_status=status_filter)

        serializer = self.get_serializer(queryset, many=True)
        return success_response(serializer.data)

    @action(detail=True, methods=["post"])
    def process_approval(self, request, pk=None):
        instance = self.get_object()
        decision = request.data.get("decision")
        remarks = request.data.get("remarks", "")

        if decision not in ["approved", "rejected", "return"]:
            return error_response("Invalid decision")

        service = WorkflowService()
        try:
            instance = service.process_approval(
                instance, request.user, decision, remarks
            )
            return success_response(ApprovalInstanceSerializer(instance).data)
        except Exception as e:
            return error_response(str(e))


class ApprovalStepViewSet(TenantScopedViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = ApprovalStep.objects.all()
    serializer_class = ApprovalStepSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ApprovalStep.objects.filter(tenant=self.get_tenant())


class NotificationViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(
            tenant=self.get_tenant(), user=self.request.user
        )

    @action(detail=False, methods=["post"])
    def mark_read(self, request):
        self.get_queryset().update(is_read=True)
        return success_response(message="All notifications marked as read")
