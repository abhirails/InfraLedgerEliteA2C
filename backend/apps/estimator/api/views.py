from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from decimal import Decimal
from django.core.exceptions import ValidationError

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.ssr.models import SSRItem, SSRVersion
from apps.estimator.models import ProjectEstimate, BOQItem, RevisionRequest
from apps.estimator.serializers import (
    ProjectEstimateSerializer,
    BOQItemSerializer,
)


class ProjectEstimateViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = ProjectEstimate.objects.all()
    serializer_class = ProjectEstimateSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ProjectEstimate.objects.filter(
            tenant=self.get_tenant()
        ).select_related("ssr_version")

    def create(self, request, *args, **kwargs):
        ssr_id = request.data.get("ssr_version")
        if not ssr_id:
            return error_response("SSR version is mandatory for estimate creation")

        try:
            ssr = SSRVersion.objects.get(
                pk=ssr_id, tenant=self.get_tenant(), status="active"
            )
        except SSRVersion.DoesNotExist:
            return error_response("Invalid or inactive SSR version")

        return super().create(request, *args, **kwargs)

    def update(self, request, *args, **kwargs):
        est = self.get_object()
        if est.is_locked:
            return error_response(
                "Locked estimates cannot be edited. Create a revision instead.",
                status_code=423,
            )
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        est = self.get_object()
        if est.is_locked:
            return error_response(
                "Cannot delete locked estimate",
                status_code=423,
            )
        return super().destroy(request, *args, **kwargs)

    @action(detail=True, methods=["post"])
    def lock(self, request, pk=None):
        est = self.get_object()
        if est.status != "approved":
            if est.is_locked:
                return success_response(message="Estimate is already locked")
            return error_response("Only approved estimates can be locked")

        authority = request.data.get("authority", "")
        reason = request.data.get("reason", "")

        try:
            result = est.lock_estimate(request.user, authority, reason)
            ser = self.get_serializer(est)
            return success_response(ser.data, message="Estimate locked and immutable")
        except Exception as e:
            return error_response(str(e))

    @action(detail=True, methods=["post"])
    def request_revision(self, request, pk=None):
        est = self.get_object()
        if not est.is_locked:
            return error_response("Only locked estimates may be revised")

        new_ssr_id = request.data.get("new_ssr_version_id")
        reason = request.data.get("reason", "")
        new_ssr = None
        if new_ssr_id:
            try:
                new_ssr = SSRVersion.objects.get(
                    pk=new_ssr_id, tenant=self.get_tenant()
                )
            except SSRVersion.DoesNotExist:
                return error_response("Invalid SSR version supplied")

        rev = RevisionRequest.objects.create(
            tenant=self.get_tenant(),
            estimate=est,
            requested_by=request.user,
            reason=reason,
            proposed_ssr_version=new_ssr,
            status="pending",
        )
        return success_response(
            {"revision_request_id": rev.id},
            message="Revision request created, awaiting approval",
        )

    @action(detail=True, methods=["post"])
    def create_revision(self, request, pk=None):
        est = self.get_object()
        if not est.is_locked:
            return error_response("Only locked estimates can be revised")

        new_ssr_id = request.data.get("new_ssr_version_id")
        new_ssr = None
        if new_ssr_id:
            try:
                new_ssr = SSRVersion.objects.get(
                    pk=new_ssr_id, tenant=self.get_tenant()
                )
            except SSRVersion.DoesNotExist:
                return error_response("Invalid SSR version supplied")

        try:
            new_est = est.create_revision(new_ssr_version=new_ssr)
            ser = self.get_serializer(new_est)
            return success_response(ser.data, message="New revision created")
        except ValidationError as e:
            return error_response(str(e))

    @action(detail=True, methods=["get"])
    def ssr_snapshot(self, request, pk=None):
        est = self.get_object()
        if not est.is_locked:
            return error_response("Estimate not locked; no snapshot available")
        return success_response(est.ssr_snapshot)

    @action(detail=True, methods=["post"])
    def submit(self, request, pk=None):
        est = self.get_object()
        est.status = "submitted"
        est.save(update_fields=["status"])
        return success_response(self.get_serializer(est).data, message="Estimate submitted")

    @action(detail=True, methods=["post"])
    def approve(self, request, pk=None):
        est = self.get_object()
        est.status = "approved"
        est.save(update_fields=["status"])
        return success_response(self.get_serializer(est).data, message="Estimate approved")

    @action(detail=True, methods=["post"])
    def revise(self, request, pk=None):
        """Action for handling revision status transitions."""
        est = self.get_object()
        est.status = "draft"
        est.is_locked = False
        est.save(update_fields=["status", "is_locked"])
        return success_response(self.get_serializer(est).data, message="Estimate moved to draft for revision")


class BOQItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = BOQItem.objects.all()
    serializer_class = BOQItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return BOQItem.objects.filter(
            tenant=self.get_tenant(),
            estimate_id=self.kwargs["estimate_pk"],
        )

    def perform_create(self, serializer):
        serializer.save(
            tenant=self.get_tenant(),
            estimate_id=self.kwargs["estimate_pk"],
        )


class SSRItemSearchViewSet(TenantScopedViewSetMixin, viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        query = request.GET.get("query", "")
        department = request.GET.get("department")

        tenant = self.get_tenant()
        queryset = SSRItem.objects.filter(
            tenant=tenant,
            version__status="active",
        )

        if query:
            from django.db.models import Q

            queryset = queryset.filter(
                Q(item_code__icontains=query)
                | Q(description__icontains=query)
            )

        if department:
            queryset = queryset.filter(version__department=department)

        from apps.ssr.serializers import SSRItemSerializer

        total = queryset.count()
        items = queryset[:50]

        return success_response({
            "count": total,
            "limit": 50,
            "results": SSRItemSerializer(items, many=True).data,
        })
