from django.urls import path
from .views import HealthCheckView, AuditLogView, UserProfileView

urlpatterns = [
    path("health/", HealthCheckView.as_view(), name="health-check"),
    path("audit/", AuditLogView.as_view(), name="audit-log"),
    path("me/", UserProfileView.as_view(), name="user-profile"),
]
