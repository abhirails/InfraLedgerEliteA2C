from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from decimal import Decimal
import datetime

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.tender.models import (
    Tender, TenderItem, Contractor, Bid, BidItem,
    ComparativeStatement, WorkOrder,
)
from apps.tender.serializers import (
    TenderSerializer, TenderItemSerializer, ContractorSerializer,
    BidSerializer, BidItemSerializer, ComparativeStatementSerializer,
    WorkOrderSerializer,
)
# from apps.tender.services.tender_service import TenderService # Placeholder if not exists
from apps.estimator.models import ProjectEstimate


class TenderViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = TenderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Tender.objects.filter(tenant=self.get_tenant()).select_related(
            "estimate", "estimate__ssr_version"
        )

    @action(detail=False, methods=["post"], url_path="create-from-estimate")
    def create_from_estimate(self, request):
        estimate_id = request.data.get("estimate_id")
        if not estimate_id:
            return error_response("estimate_id is required")

        try:
            estimate = ProjectEstimate.objects.get(
                id=estimate_id, tenant=self.get_tenant()
            )
        except ProjectEstimate.DoesNotExist:
            return error_response("Estimate not found", status_code=status.HTTP_404_NOT_FOUND)

        if estimate.status not in ("approved", "locked"):
            return error_response("Only approved or locked estimates can be used")

        from apps.core.financial import get_active_policy
        policy = get_active_policy(self.get_tenant().id, estimate.ssr_version_id)
        
        if policy:
            em_rate = policy.earnest_money_rate
            sd_rate = policy.security_deposit_rate
        else:
            em_rate = Decimal("0.01")
            sd_rate = Decimal("0.05")

        tender = Tender.objects.create(
            tenant=self.get_tenant(),
            estimate=estimate,
            tender_number=f"TND-{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}",
            title=estimate.title,
            department=estimate.department or "",
            location=getattr(estimate, "location", ""),
            work_description=f"Tender generated from estimate {estimate.estimate_number}",
            estimated_amount=estimate.net_amount,
            earnest_money=estimate.net_amount * em_rate,
            security_deposit=estimate.net_amount * sd_rate,
            status="draft",
            is_ssr_based=True,
        )

        for boq in estimate.boq_items.all():
            TenderItem.objects.create(
                tenant=self.get_tenant(),
                tender=tender,
                boq_item=boq,
                item_number=boq.item_number,
                description=boq.description,
                unit=boq.unit,
                estimated_quantity=boq.quantity,
                estimated_rate=boq.rate,
                estimated_amount=boq.total_amount,
                ssr_item=boq.ssr_item if boq.is_ssr_based else None,
                ssr_rate=boq.original_ssr_rate,
            )

        return success_response(
            TenderSerializer(tender).data,
            message="Tender created from estimate",
            status_code=status.HTTP_201_CREATED,
        )

    @action(detail=True, methods=["post"])
    def evaluate_bids(self, request, pk=None):
        tender = self.get_object()
        # In case TenderService isn't fully implemented, provide error if missing
        try:
            from apps.tender.services.tender_service import TenderService
            service = TenderService()
            results = service.evaluate_bids(tender)
            return success_response(
                {"evaluated_bids": len(results)},
                message="Bid evaluation complete",
            )
        except (ImportError, Exception) as e:
            return error_response(str(e))


class TenderItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = TenderItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return TenderItem.objects.filter(
            tenant=self.get_tenant(),
            tender_id=self.kwargs["tender_pk"],
        )


class ContractorViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = ContractorSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Contractor.objects.filter(tenant=self.get_tenant())


class BidViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = BidSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Bid.objects.filter(tenant=self.get_tenant())


class BidItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = BidItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return BidItem.objects.filter(
            tenant=self.get_tenant(),
            bid_id=self.kwargs["bid_pk"],
        )


class ComparativeStatementViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = ComparativeStatementSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ComparativeStatement.objects.filter(tenant=self.get_tenant())


class WorkOrderViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = WorkOrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return WorkOrder.objects.filter(tenant=self.get_tenant())
