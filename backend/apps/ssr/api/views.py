from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
import threading

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.ssr.models import (
    SSRSourceFile, SSRIngestionTask, SSRMarkdownPage,
    SSRItemStaging, SSRVersion, SSRItem, SSRSheet,
)
from apps.ssr.serializers import (
    SSRSourceFileSerializer, SSRIngestionTaskSerializer,
    SSRMarkdownPageSerializer, SSRItemStagingSerializer,
    SSRVersionSerializer, SSRItemSerializer,
)
from apps.ssr.tasks.ingestion_tasks import process_ssr_upload, ai_semantic_reconstruction
from apps.ssr.services.promotion_service import PromotionService


PURGE_CONFIRM_PHRASES = {
    "public": "PURGE-PUBLIC",
    "subdomain": "PURGE-SUBDOMAIN",
    "tenant": "PURGE-TENANT",
    "all": "PURGE-ALL",
}


def get_required_purge_phrase(scope: str, tenant=None) -> str:
    """
    Get the required purge phrase for a given scope.
    If scope is 'subdomain', uses the actual tenant subdomain.
    """
    scope = (scope or "public").lower().strip()
    
    if scope == "subdomain":
        # Resolve subdomain from tenant if provided, else use context
        t = tenant or getattr(threading.local(), "tenant", None)
        if t:
            # Use subdomain attribute if it exists, otherwise schema_name
            subdomain = getattr(t, "subdomain", t.schema_name)
            return f"PURGE-{subdomain.upper()}"
        return "PURGE-PUBLIC" # Default fallback for safety
        
    return PURGE_CONFIRM_PHRASES.get(scope, "PURGE-PUBLIC")


def validate_purge_confirmation(request, scope: str, tenant=None):
    """
    Validates that the correct confirm_phrase was sent in the request.
    Returns an error Response if invalid, otherwise None.
    """
    expected_phrase = get_required_purge_phrase(scope, tenant)
    received_phrase = request.data.get("confirm_phrase", "")

    if received_phrase != expected_phrase:
        return error_response(
            error=f"Confirmation phrase mismatch. Expected: '{expected_phrase}'",
            detail={
                "instructions": f"To purge this data, send confirm_phrase='{expected_phrase}' in your request body.",
                "expected_phrase": expected_phrase,
                "received_phrase": received_phrase,
                "scope": scope,
                "tenant_schema": tenant.schema_name if tenant else "unknown"
            },
            status_code=status.HTTP_400_BAD_REQUEST
        )
    return None



class SSRSourceFileViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = SSRSourceFile.objects.all()
    serializer_class = SSRSourceFileSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        # TenantScopedViewSetMixin handles the tenant injection via super().perform_create()
        # but we also want to track the user who uploaded it.
        serializer.save(
            tenant=self.get_tenant(),
            uploaded_by=self.request.user
        )

    @action(detail=True, methods=["post"])
    def process(self, request, pk=None):
        """
        Trigger ingestion pipeline for an uploaded file.
        FIX: Move Celery task dispatch OUTSIDE the atomic block
        to prevent ghost tasks on transaction rollback.
        """
        from django.db import transaction

        tenant = self.get_tenant()

        # Phase 1: Atomic state transition (no external side effects)
        with transaction.atomic():
            source_file = SSRSourceFile.objects.select_for_update().filter(
                pk=pk,
                tenant=tenant,
            ).first()

            if not source_file:
                return error_response("Source file not found", status_code=status.HTTP_404_NOT_FOUND)

            existing_task = SSRIngestionTask.objects.filter(
                tenant=tenant,
                source_file=source_file,
                status__in=["pending", "processing"]
            ).exists()

            if existing_task:
                return error_response("An ingestion task is already active for this file")

            source_file.upload_status = "processing"
            source_file.save(update_fields=["upload_status"])

            task = SSRIngestionTask.objects.create(
                tenant=tenant,
                source_file=source_file,
                task_type=source_file.file_type,
                file_name=source_file.file_name,
                status="pending",
            )

            # Capture IDs before committing
            task_id = task.id
            source_file_id = source_file.id

        # Phase 2: Dispatch Celery task AFTER transaction commits
        from apps.ssr.tasks.ingestion_tasks import process_ssr_upload

        async_result = process_ssr_upload.apply_async(
            args=[source_file_id, task_id],
            queue="ingestion",
        )

        return success_response(
            {
                "task_id": task_id,
                "celery_task_id": async_result.id,
            },
            message="SSR ingestion pipeline started",
            status_code=status.HTTP_202_ACCEPTED,
        )

    @action(detail=False, methods=["post"])
    def purge(self, request):
        """
        CRITICAL: Delete all SSR-related data for the current tenant.
        Requires ADMIN role and a unique confirmation phrase.
        """
        tenant = self.get_tenant()
        user_role = getattr(request.user, "role", "")
        
        # 1. Role Check
        if user_role != "ADMIN" and not request.user.is_superuser:
            raise PermissionDenied("Only ADMIN users can purge SSR data")

        # 2. Confirmation Phrase Check
        scope = request.data.get("scope", "subdomain")
        confirmation_error = validate_purge_confirmation(request, scope, tenant)
        if confirmation_error:
            return confirmation_error


        # 3. Execution
        # Delete in order of dependencies
        from apps.ssr.models import SSRPromotionBatch
        SSRPromotionBatch.objects.filter(tenant=tenant).delete()
        SSRItemStaging.objects.filter(tenant=tenant).delete()
        SSRMarkdownPage.objects.filter(tenant=tenant).delete()
        SSRSheet.objects.filter(tenant=tenant).delete()
        SSRIngestionTask.objects.filter(tenant=tenant).delete()
        
        # Bypass ProtectedDeleteManager for force purge
        SSRItem._base_manager.filter(tenant=tenant).delete()
        SSRVersion._base_manager.filter(tenant=tenant).delete()
        
        # Finally delete source files
        count = SSRSourceFile.objects.filter(tenant=tenant).delete()[0]

        return success_response(
            {"deleted_count": count},
            message=f"Purged all SSR data for tenant {tenant.name}",
        )

    @action(detail=True, methods=["get"])
    def pages(self, request, pk=None):
        source_file = self.get_object()
        if source_file.file_type != "pdf":
            return error_response("Not a PDF file")

        pages = SSRMarkdownPage.objects.filter(
            tenant=self.get_tenant(),
            source_file=source_file,
        ).order_by("page_number")

        serializer = SSRMarkdownPageSerializer(pages, many=True)
        return success_response(serializer.data)


class SSRMarkdownPageViewSet(TenantScopedViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = SSRMarkdownPage.objects.all()
    serializer_class = SSRMarkdownPageSerializer
    permission_classes = [IsAuthenticated]


class SSRItemStagingViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = SSRItemStaging.objects.all()
    serializer_class = SSRItemStagingSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["post"])
    def bulk_promote(self, request):
        staging_ids = request.data.get("staging_ids", [])
        version_id = request.data.get("version_id")

        if not staging_ids or not version_id:
            return error_response("Missing staging_ids or version_id")

        service = PromotionService()
        promoted_count = service.bulk_promote_staging_items(
            staging_ids=staging_ids,
            version_id=version_id,
            tenant_id=self.get_tenant().id,
            user_id=request.user.id,
        )

        return success_response(
            {"promoted_count": promoted_count},
            message=f"Promoted {promoted_count} items",
        )

    @action(detail=False, methods=["post"])
    def bulk_review(self, request):
        """
        Mark staging items as 'reviewed' so they can be promoted.
        This is the step BEFORE promotion.

        Payload: { "staging_ids": [1, 2, 3], "action": "review" | "reject" }
        """
        staging_ids = request.data.get("staging_ids", [])
        action = request.data.get("action", "review")

        if action not in ("review", "reject"):
            return error_response("Action must be 'review' or 'reject'")

        new_status = "reviewed" if action == "review" else "rejected"

        updated = SSRItemStaging.objects.filter(
            id__in=staging_ids,
            tenant=self.get_tenant(),
            review_status="pending",
        ).update(review_status=new_status)

        return success_response(
            {"updated_count": updated, "new_status": new_status},
            message=f"Marked {updated} items as {new_status}",
        )

    @action(detail=False, methods=["get"])
    def review_queue(self, request):
        """Get items needing review."""
        min_confidence = float(request.GET.get("min_confidence", "0.7"))
        task_id = request.GET.get("task_id")

        service = PromotionService()
        items = service.get_staging_items_for_review(
            tenant_id=self.get_tenant().id,
            task_id=task_id,
            min_confidence=min_confidence,
        )

        serializer = self.get_serializer(items, many=True)
        return success_response(
            serializer.data,
            message=f"{items.count()} items in review queue",
        )

    @action(detail=False, methods=["post"])
    def ai_reconstruct(self, request):
        """Trigger AI semantic reconstruction on pending items."""
        task_id = request.data.get("task_id")

        if not task_id:
            return error_response("task_id is required")

        ai_semantic_reconstruction.delay(task_id)
        return success_response(
            message="AI reconstruction started",
        )


class SSRItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = SSRItem.objects.all()
    serializer_class = SSRItemSerializer
    permission_classes = [IsAuthenticated]


class SSRIngestionTaskViewSet(TenantScopedViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = SSRIngestionTask.objects.all()
    serializer_class = SSRIngestionTaskSerializer
    permission_classes = [IsAuthenticated]
