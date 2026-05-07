from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.billing.models import (
    MeasurementBook,
    MBItem,
    RABill,
    RABillItem,
    Deduction,
)
from apps.billing.serializers import (
    MeasurementBookSerializer,
    MBItemSerializer,
    RABillSerializer,
    RABillItemSerializer,
    DeductionSerializer,
)
from apps.billing.services.billing_service import BillingService
from apps.tender.models import WorkOrder


class MeasurementBookViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = MeasurementBook.objects.all()
    serializer_class = MeasurementBookSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return MeasurementBook.objects.filter(
            tenant=self.get_tenant()
        ).select_related("work_order")

    @action(detail=False, methods=["post"])
    def create_from_workorder(self, request):
        work_order_id = request.data.get("work_order_id")
        try:
            work_order = WorkOrder.objects.get(
                pk=work_order_id, tenant=self.get_tenant()
            )
        except WorkOrder.DoesNotExist:
            return error_response("Work order not found", status_code=404)

        service = BillingService()
        try:
            mb = service.create_measurement_book(
                work_order,
                request.data.get("period_from"),
                request.data.get("period_to"),
                request.user,
                request.data.get("items", []),
            )
            return success_response(
                MeasurementBookSerializer(mb).data,
                message="Measurement book created",
            )
        except Exception as e:
            return error_response(str(e))


class MBItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = MBItem.objects.all()
    serializer_class = MBItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return MBItem.objects.filter(
            tenant=self.get_tenant(),
            measurement_book_id=self.kwargs["mb_pk"],
        )


class RABillViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = RABill.objects.all()
    serializer_class = RABillSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return RABill.objects.filter(tenant=self.get_tenant())

    @action(detail=False, methods=["post"])
    def create_from_mb(self, request):
        mb_id = request.data.get("mb_id")
        try:
            mb = MeasurementBook.objects.get(
                pk=mb_id, tenant=self.get_tenant()
            )
        except MeasurementBook.DoesNotExist:
            return error_response("Measurement book not found", status_code=404)

        service = BillingService()
        try:
            ra_bill = service.create_ra_bill(
                mb, request.user, request.data.get("deductions", {})
            )
            return success_response(RABillSerializer(ra_bill).data)
        except Exception as e:
            return error_response(str(e))


class RABillItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = RABillItem.objects.all()
    serializer_class = RABillItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return RABillItem.objects.filter(
            tenant=self.get_tenant(),
            ra_bill_id=self.kwargs["ra_bill_pk"],
        )


class DeductionViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = Deduction.objects.all()
    serializer_class = DeductionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Deduction.objects.filter(tenant=self.get_tenant())
