from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from django.core.exceptions import ValidationError
import uuid

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.ssr.models import SSRVersion, SSRItem
from apps.ssr.serializers import SSRVersionSerializer


class SSRVersionViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    """Endpoint for SSR version lifecycle."""

    serializer_class = SSRVersionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return SSRVersion.objects.filter(
            tenant=self.get_tenant()
        ).order_by("-effective_from")

    @action(detail=True, methods=["post"])
    def activate(self, request, pk=None):
        version = self.get_object()
        try:
            version.activate(request.user)
            return success_response(
                message=f"Activated SSR version {version.name}",
            )
        except ValidationError as e:
            return error_response(str(e))

    @action(detail=True, methods=["post"], url_path="create-revision")
    def create_revision(self, request, pk=None):
        src = self.get_object()
        tenant = self.get_tenant()
        
        effective_from = request.data.get("effective_from")
        if effective_from:
            from django.utils.dateparse import parse_date
            parsed_date = parse_date(str(effective_from))
            if not parsed_date:
                return error_response("Invalid effective_from date. Use YYYY-MM-DD")
        else:
            parsed_date = src.effective_from

        try:
            new_version = SSRVersion.objects.create(
                tenant=tenant,
                name=request.data.get("name", f"{src.name} (Rev)"),
                version_number=request.data.get(
                    "version_number", f"{src.version_number}.1"
                ),
                version_code=request.data.get(
                    "version_code", f"{src.version_code}_rev"
                ),
                effective_from=parsed_date,
                department=src.department,
                region=src.region,
                schedule_type=src.schedule_type,
                base_version=src,
                status="draft",
                uploaded_by=request.user,
            )

            # Safe clone: create NEW SSRItem objects with fresh UUIDs
            # and reset all validation/checksum state
            items_to_create = []
            seen_codes = set()
            
            for item in src.items.all():
                if item.item_code in seen_codes:
                    continue
                seen_codes.add(item.item_code)
                
                items_to_create.append(
                    SSRItem(
                        tenant=tenant,
                        version=new_version,
                        uuid=uuid.uuid4(),  # Fresh UUID — never copy
                        item_code=item.item_code,
                        description=item.description,
                        unit=item.unit,
                        rate=item.rate,
                        labour_rate=item.labour_rate,
                        material_rate=item.material_rate,
                        machinery_rate=item.machinery_rate,
                        category=item.category,
                        chapter=item.chapter,
                        subchapter=item.subchapter,
                        source_file=item.source_file,
                        sheet=item.sheet,
                        page=item.page,
                        confidence=item.confidence,
                        raw_row_data=item.raw_row_data,
                        normalized_data=item.normalized_data,
                        metadata_json=item.metadata_json,
                        # Explicitly reset validation state
                        is_validated=False,
                        validation_errors=[],
                        created_by=request.user,
                    )
                )

            SSRItem.objects.bulk_create(items_to_create, batch_size=500)

            # Update item count on new version from DB to be 100% accurate
            new_version.total_items = new_version.items.count()
            
            # Re-validate all cloned items since bulk_create bypasses .save()
            for item in new_version.items.all():
                item.validate_rates()
                
            new_version.save(update_fields=["total_items"])

            ser = SSRVersionSerializer(new_version)
            return success_response(
                ser.data, message="New revision created"
            )
        except Exception as e:
            return error_response(str(e))

    @action(detail=False, methods=["get"], url_path="available")
    def available(self, request):
        schedule_type = request.GET.get("schedule_type")
        department = request.GET.get("department")

        tenant = self.get_tenant()
        queryset = SSRVersion.objects.filter(
            tenant=tenant, status="active"
        )
        if schedule_type:
            queryset = queryset.filter(schedule_type=schedule_type)
        if department:
            queryset = queryset.filter(department=department)

        ser = SSRVersionSerializer(queryset, many=True)
        return success_response(ser.data)
