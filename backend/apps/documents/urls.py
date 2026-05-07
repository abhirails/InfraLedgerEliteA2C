# backend/apps/documents/urls.py
from rest_framework.routers import DefaultRouter
from apps.documents.api.views import PDFDocumentViewSet, DynamicCanonicalRowViewSet

router = DefaultRouter()
router.register(r"documents/pdf", PDFDocumentViewSet, basename="pdf-document")
router.register(r"canonical-rows", DynamicCanonicalRowViewSet, basename="canonical-row")

urlpatterns = router.urls
