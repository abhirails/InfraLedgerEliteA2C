from rest_framework import serializers
from apps.estimator.models import (
    ProjectEstimate, BOQItem, QuantityCalculation,
    RateAnalysis, EstimateDocument, RevisionRequest, RevisionAudit,
)


class BOQItemSerializer(serializers.ModelSerializer):
    """Serializer that matches the ACTUAL BOQItem model fields."""

    ssr_item_code = serializers.CharField(
        source="ssr_item.item_code", read_only=True, default=None
    )

    class Meta:
        model = BOQItem
        fields = [
            "id",
            "uuid",
            "item_number",
            "description",
            "unit",
            "rate",
            "quantity",
            "total_amount",
            "is_ssr_based",
            "ssr_item",
            "ssr_item_code",
            "labour_rate",
            "material_rate",
            "machinery_rate",
            "original_ssr_rate",
            "is_rate_locked",
            "remarks",
            "metadata",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id", "uuid", "total_amount", "original_ssr_rate",
        ]


class QuantityCalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuantityCalculation
        fields = "__all__"


class RateAnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = RateAnalysis
        fields = "__all__"


class EstimateDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstimateDocument
        fields = "__all__"


class ProjectEstimateSerializer(serializers.ModelSerializer):
    boq_items = BOQItemSerializer(many=True, read_only=True)
    status_display = serializers.CharField(
        source="get_status_display", read_only=True
    )
    ssr_version_name = serializers.CharField(
        source="ssr_version.name", read_only=True
    )
    created_by_name = serializers.CharField(
        source="created_by.username", read_only=True, default=None
    )

    class Meta:
        model = ProjectEstimate
        fields = [
            "id",
            "uuid",
            "estimate_number",
            "version",
            "title",
            "location",
            "department",
            "estimate_type",
            "funding_source",
            "scheme",
            "total_amount",
            "labour_cess",
            "gst",
            "contingency",
            "royalty",
            "other_charges",
            "net_amount",
            "status",
            "status_display",
            "is_locked",
            "ssr_version",
            "ssr_version_name",
            "created_by_name",
            "boq_items",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id", "uuid", "estimate_number", "version",
            "total_amount", "net_amount",
        ]


class ProjectEstimateCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectEstimate
        fields = [
            "title", "location", "department", "estimate_type",
            "funding_source", "scheme", "ssr_version",
        ]


class BOQItemCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = BOQItem
        fields = [
            "item_number", "description", "unit", "rate", "quantity",
            "is_ssr_based", "ssr_item", "remarks",
        ]


class RevisionRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = RevisionRequest
        fields = "__all__"
        read_only_fields = ["tenant", "requested_by"]
