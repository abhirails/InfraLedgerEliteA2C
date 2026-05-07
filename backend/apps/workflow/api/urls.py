from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ApprovalWorkflowViewSet, ApprovalInstanceViewSet,
    ApprovalStepViewSet, NotificationViewSet
)

router = DefaultRouter()
router.register(r'workflows', ApprovalWorkflowViewSet, basename='workflow-config')
router.register(r'approvals', ApprovalInstanceViewSet, basename='approval')
router.register(r'approval-steps', ApprovalStepViewSet, basename='approval-step')
router.register(r'notifications', NotificationViewSet, basename='notification')

urlpatterns = [
    path('', include(router.urls)),
]
