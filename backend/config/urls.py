from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("admin/", admin.site.urls),

    # JWT Auth
    path("api/v1/auth/token/", TokenObtainPairView.as_view(), name="token_obtain"),
    path("api/v1/auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    # Versioned API endpoints
    path("api/v1/core/", include("apps.core.api.urls")),
    path("api/v1/ssr/", include("apps.ssr.api.urls")),
    path("api/v1/estimator/", include("apps.estimator.api.urls")),
    path("api/v1/workflow/", include("apps.workflow.api.urls")),
    path("api/v1/tender/", include("apps.tender.api.urls")),
    path("api/v1/billing/", include("apps.billing.api.urls")),
    path("api/v1/ai/", include("apps.ai_agent.api.urls")),
    path("api/v1/analytics/", include("apps.analytics.api.urls")),
    path("api/v1/documents/", include("apps.documents.urls")),
    path("api/v1/vision/", include("apps.vision.urls")),
]

if settings.DEBUG:
    from django.conf.urls.static import static
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
