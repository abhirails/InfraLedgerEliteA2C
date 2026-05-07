"""
apps/ssr/api/explorer_views.py — SSR Explorer API.

Provides frontend-compatible endpoints for browsing and searching
ingested SSR data with support for:
- Multi-sheet tabs
- Merged header expansion
- Paginated row access
- Full-text search
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q, Prefetch

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response, paginated_response
from apps.ssr.models import (
    SSRSourceFile, SSRSheet, SSRMarkdownPage,
    SSRTableBlock, SSRRow, SSRCell, SSRItem,
    SSRExtractedTable, SSRFileDataset, SSRTableGroup, SSRNormalizedTableRow,
    SSRCanonicalTable, SSRCanonicalRow, SSRHeaderGroup
)
from apps.ssr.serializers import (
    SSRSourceFileDetailSerializer, SSRSheetSerializer,
    SSRMarkdownPageDetailSerializer, SSRTableBlockSerializer,
    SSRItemSerializer, SSRExtractedTableSerializer,
    SSRFileDatasetSerializer, SSRTableGroupSerializer, SSRNormalizedTableRowSerializer,
    SSRCanonicalTableSerializer, SSRCanonicalRowSerializer
)
from apps.ssr.services.file_dataset_service import FileDatasetBuildService


class SSRExplorerPagination(LimitOffsetPagination):
    default_limit = 100
    max_limit = 1000


class SSRExplorerViewSet(TenantScopedViewSetMixin, viewsets.ViewSet):
    """SSR Explorer — browse source files, sheets, pages, and search."""

    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["get"])
    def source_files(self, request):
        """List all source files with metadata."""
        tenant = self.get_tenant()
        files = SSRSourceFile.objects.filter(
            tenant=tenant
        ).order_by("-uploaded_at")

        serializer = SSRSourceFileDetailSerializer(files, many=True)
        return success_response(serializer.data)

    @action(detail=False, methods=["get"], url_path="source-files/(?P<source_pk>[^/.]+)/sheets")
    def sheets(self, request, source_pk=None):
        """Get sheets for an Excel source file."""
        tenant = self.get_tenant()
        try:
            source_file = SSRSourceFile.objects.get(
                id=source_pk, tenant=tenant
            )
        except (SSRSourceFile.DoesNotExist, ValueError):
            return error_response("Source file not found", status_code=status.HTTP_404_NOT_FOUND)

        if source_file.file_type != "excel":
            return error_response("Not an Excel file")

        sheets = SSRSheet.objects.filter(
            tenant=tenant,
            source_file=source_file,
        ).order_by("sheet_index")

        serializer = SSRSheetSerializer(sheets, many=True)
        return success_response({
            "source_file": SSRSourceFileDetailSerializer(source_file).data,
            "sheets": serializer.data,
        })

    @action(detail=False, methods=["get"], url_path="sheets/(?P<sheet_pk>[^/.]+)/data")
    def sheet_data(self, request, sheet_pk=None):
        """
        Paginated row data for a sheet — optimized for virtual scrolling.
        Supports both Excel (metadata JSON) and PDF (SSRRow/SSRCell).
        """
        tenant = self.get_tenant()
        try:
            sheet = SSRSheet.objects.get(id=sheet_pk, tenant=tenant)
        except (SSRSheet.DoesNotExist, ValueError):
            return error_response("Sheet not found", status_code=status.HTTP_404_NOT_FOUND)

        # Handle Excel (Stored in Metadata)
        metadata_rows = sheet.metadata.get("rows", [])
        if metadata_rows:
            limit = int(request.GET.get("limit", 100))
            offset = int(request.GET.get("offset", 0))
            
            page_data = metadata_rows[offset : offset + limit]
            
            serialized_rows = []
            for row in page_data:
                cells = []
                for idx, val in enumerate(row.get("values", [])):
                    cells.append({
                        "col": idx,
                        "value": val,
                        "type": "string", # Excel values are usually pre-formatted in row_data
                        "merged": False,
                    })
                
                serialized_rows.append({
                    "row_index": row.get("row_index"),
                    "row_type": row.get("row_type"),
                    "cells": cells,
                })

            return paginated_response(
                serialized_rows,
                total_count=len(metadata_rows),
            )

        # Fallback to PDF Structure (SSRRow/SSRCell)
        rows_qs = SSRRow.objects.filter(
            tenant=tenant, table__page__source_file=sheet.source_file,
        ).order_by("row_index").prefetch_related(
            Prefetch("ssrcell_set", queryset=SSRCell.objects.order_by("column_index"))
        )

        paginator = SSRExplorerPagination()
        page = paginator.paginate_queryset(rows_qs, request)

        serialized_rows = []
        for row in page:
            cells = [
                {
                    "col": cell.column_index,
                    "value": cell.value,
                    "type": cell.data_type,
                    "merged": cell.is_merged,
                }
                for cell in row.ssrcell_set.all()
            ]
            serialized_rows.append({
                "row_index": row.row_index,
                "row_type": row.row_type,
                "cells": cells,
            })

        return paginated_response(
            serialized_rows,
            total_count=rows_qs.count(),
        )

    @action(detail=False, methods=["get"], url_path="pages/(?P<page_pk>[^/.]+)/data")
    def page_data(self, request, page_pk=None):
        """Get detailed data for a specific PDF page."""
        tenant = self.get_tenant()
        try:
            page = SSRMarkdownPage.objects.get(id=page_pk, tenant=tenant)
        except (SSRMarkdownPage.DoesNotExist, ValueError):
            return error_response("Page not found", status_code=status.HTTP_404_NOT_FOUND)

        table_blocks = SSRTableBlock.objects.filter(
            tenant=tenant, page=page,
        ).prefetch_related(
            Prefetch("ssrrow_set", queryset=SSRRow.objects.order_by("row_index"))
        )
        
        extracted_tables = SSRExtractedTable.objects.filter(
            tenant=tenant, markdown_page=page,
        ).order_by("table_index")

        page_serializer = SSRMarkdownPageDetailSerializer(page)
        tables_serializer = SSRTableBlockSerializer(table_blocks, many=True)
        extracted_serializer = SSRExtractedTableSerializer(extracted_tables, many=True)

        return success_response({
            "page": page_serializer.data,
            "tables": tables_serializer.data,
            "layout_tables": tables_serializer.data,
            "extracted_tables": extracted_serializer.data,
        })

    @action(detail=False, methods=["get"], url_path="source-files/(?P<source_pk>[^/.]+)/pdf-pages")
    def pdf_pages(self, request, source_pk=None):
        """Get all markdown pages for a PDF source file."""
        tenant = self.get_tenant()
        try:
            source_file = SSRSourceFile.objects.get(
                id=source_pk, tenant=tenant, file_type="pdf"
            )
        except (SSRSourceFile.DoesNotExist, ValueError):
            return error_response("PDF source file not found", status_code=status.HTTP_404_NOT_FOUND)

        pages = SSRMarkdownPage.objects.filter(
            tenant=tenant,
            source_file=source_file,
        ).order_by("page_number")

        serializer = SSRMarkdownPageDetailSerializer(pages, many=True)
        return success_response(serializer.data)

    @action(detail=False, methods=["get"])
    def search(self, request):
        """
        Full-text search across SSR items.
        Params: q (required), sheet_id (optional)
        """
        query = request.GET.get("q", "").strip()
        if not query:
            return error_response("Missing query parameter 'q'")

        tenant = self.get_tenant()
        qs = SSRItem.objects.filter(
            tenant=tenant,
        ).filter(
            Q(item_code__icontains=query)
            | Q(description__icontains=query)
            | Q(category__icontains=query)
            | Q(chapter__icontains=query)
        )

        sheet_id = request.GET.get("sheet_id")
        if sheet_id:
            qs = qs.filter(sheet_id=sheet_id)

        qs = qs.order_by("-confidence")[:100]

        serializer = SSRItemSerializer(qs, many=True)
        return success_response(
            {
                "query": query,
                "count": len(serializer.data),
                "items": serializer.data,
            }
        )

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from apps.ssr.models import SSRSourceFile, SSRExtractedTable
from apps.ssr.serializers import SSRExtractedTableSerializer


class ExtractedTablesListView(TenantScopedViewSetMixin, APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, source_file_id):
        tenant = self.get_tenant()

        source_file = SSRSourceFile.objects.filter(
            id=source_file_id,
            tenant=tenant,
        ).first()

        if not source_file:
            return error_response("Source file not found", status_code=status.HTTP_404_NOT_FOUND)

        tables = SSRExtractedTable.objects.filter(
            tenant=tenant,
            source_file=source_file,
        ).order_by("page_number", "table_index")

        table_type = request.query_params.get("type")
        page_number = request.query_params.get("page")

        if table_type:
            tables = tables.filter(detected_table_type=table_type)

        if page_number:
            tables = tables.filter(page_number=page_number)

        return success_response({
            "source_file": {
                "id": source_file.id,
                "file_name": source_file.file_name,
                "file_type": source_file.file_type,
                "upload_status": source_file.upload_status,
            },
            "count": tables.count(),
            "data": SSRExtractedTableSerializer(tables, many=True).data,
        })


class ExtractedTableDetailView(TenantScopedViewSetMixin, APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, table_id):
        tenant = self.get_tenant()

        table = SSRExtractedTable.objects.filter(
            id=table_id,
            tenant=tenant,
        ).first()

        if not table:
            return error_response("Extracted table not found", status_code=status.HTTP_404_NOT_FOUND)

        return success_response(SSRExtractedTableSerializer(table).data)

class FileDatasetViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    """
    Manage logical datasets built from extracted tables.
    """
    permission_classes = [IsAuthenticated]
    serializer_class = SSRFileDatasetSerializer
    pagination_class = SSRExplorerPagination

    def get_queryset(self):
        tenant = self.get_tenant()
        return SSRFileDataset.objects.filter(
            tenant=tenant
        ).order_by("-updated_at")

    @action(detail=False, methods=["post"], url_path="source-files/(?P<source_pk>[^/.]+)/build")
    def build(self, request, source_pk=None):
        """Build or rebuild dataset for a source file asynchronously."""
        tenant = self.get_tenant()
        try:
            source_file = SSRSourceFile.objects.get(id=source_pk, tenant=tenant)
        except SSRSourceFile.DoesNotExist:
            return error_response("Source file not found", status_code=status.HTTP_404_NOT_FOUND)

        try:
            from apps.ssr.tasks.ingestion_tasks import build_file_dataset_task
            
            # Create or update dataset to 'processing' state
            dataset, _ = SSRFileDataset.objects.update_or_create(
                tenant=tenant,
                source_file=source_file,
                defaults={
                    "name": f"Dataset for {source_file.file_name}",
                    "status": "processing",
                    "created_by": request.user,
                }
            )

            # Trigger background task
            async_result = build_file_dataset_task.apply_async(
                args=[source_file.id, request.user.id],
                queue="ingestion"
            )

            # Store the task ID for cancellation support
            dataset.celery_task_id = async_result.id
            dataset.save(update_fields=["celery_task_id"])

            return success_response({
                "message": "Dataset build started in the background",
                "status": "processing",
                "celery_task_id": async_result.id,
                "dataset": SSRFileDatasetSerializer(dataset).data
            }, status_code=status.HTTP_202_ACCEPTED)
        except Exception as e:
            return error_response(f"Failed to start build: {str(e)}")

    @action(detail=True, methods=["post"])
    def stop(self, request, pk=None):
        """Stop/Cancel an active dataset build task."""
        dataset = self.get_object()
        if dataset.status != "processing":
            return error_response("Dataset is not in processing state", status_code=status.HTTP_400_BAD_REQUEST)

        task_id = dataset.celery_task_id
        if task_id:
            from config.celery import app as celery_app
            celery_app.control.revoke(task_id, terminate=True)
            
        dataset.metadata = dataset.metadata or {}
        dataset.status = "failed"
        dataset.metadata["error"] = "Build cancelled by user"
        dataset.celery_task_id = None
        dataset.save(update_fields=["status", "metadata", "celery_task_id"])
        
        return success_response({"message": "Dataset build stopped", "status": "failed"})

    @action(detail=False, methods=["get"], url_path="source-files/(?P<source_pk>[^/.]+)/summary")
    def source_file_summary(self, request, source_pk=None):
        """Get dataset summary for a source file if it exists."""
        tenant = self.get_tenant()
        dataset = SSRFileDataset.objects.filter(tenant=tenant, source_file_id=source_pk).first()
        if not dataset:
            return success_response({
                "exists": False,
                "status": "not_built",
                "dataset": None,
            })
        return success_response({
            "exists": True,
            "status": dataset.status,
            "dataset": SSRFileDatasetSerializer(dataset).data
        })

    @action(detail=True, methods=["get"])
    def groups(self, request, pk=None):
        """List table groups in this dataset."""
        dataset = self.get_object()
        groups = SSRTableGroup.objects.filter(
            tenant=dataset.tenant,
            dataset=dataset
        ).order_by("display_name")
        return success_response(SSRTableGroupSerializer(groups, many=True).data)


class TableGroupRowsView(TenantScopedViewSetMixin, APIView):
    """
    Paginated rows for a specific table group.
    Supports search, filtering, and full-text search (PostgreSQL).
    """
    permission_classes = [IsAuthenticated]
    pagination_class = SSRExplorerPagination

    def get(self, request, group_id):
        tenant = self.get_tenant()

        try:
            group = SSRTableGroup.objects.get(id=group_id, tenant=tenant)
        except SSRTableGroup.DoesNotExist:
            return error_response(
                "Table group not found",
                status_code=status.HTTP_404_NOT_FOUND,
            )

        rows_qs = SSRNormalizedTableRow.objects.filter(
            tenant=tenant,
            table_group=group,
        ).order_by("page_number", "table_index", "row_index")

        # Optional filters
        page_number = request.query_params.get("page_number")
        if page_number:
            rows_qs = rows_qs.filter(page_number=int(page_number))

        item_no = request.query_params.get("item_no")
        if item_no:
            rows_qs = rows_qs.filter(item_no__icontains=item_no)

        search_query = request.query_params.get("search", "").strip()
        if search_query:
            # Use ILIKE for broad compatibility; SearchVector for PostgreSQL
            rows_qs = rows_qs.filter(
                Q(description__icontains=search_query)
                | Q(item_no__icontains=search_query)
                | Q(row_data__icontains=search_query)
            )

        # Pagination
        limit = int(request.query_params.get("limit", 100))
        offset = int(request.query_params.get("offset", 0))
        limit = min(limit, 1000)

        total_count = rows_qs.count()
        page_rows = rows_qs[offset : offset + limit]

        serializer = SSRNormalizedTableRowSerializer(page_rows, many=True)

        return paginated_response(
            serializer.data,
            total_count=total_count,
        )


class FingerprintReviewView(TenantScopedViewSetMixin, APIView):
    """
    NEW: Review and reclassify table fingerprints.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """List fingerprints that need human review."""
        tenant = self.get_tenant()

        source_file_id = request.query_params.get("source_file")
        fingerprints = SSRTableFingerprint.objects.filter(
            tenant=tenant,
            needs_review=True,
        ).order_by("page_number", "table_index")

        if source_file_id:
            fingerprints = fingerprints.filter(source_file_id=source_file_id)

        data = []
        for fp in fingerprints:
            data.append({
                "id": fp.id,
                "page_number": fp.page_number,
                "table_index": fp.table_index,
                "nearby_title": fp.nearby_title,
                "normalized_headers": fp.normalized_headers,
                "predicted_type": fp.predicted_type,
                "confidence": fp.confidence,
                "scores": fp.scores,
                "needs_review": fp.needs_review,
            })

        return success_response(data)

    def post(self, request):
        """Reclassify a fingerprint (human override)."""
        tenant = self.get_tenant()

        fingerprint_id = request.data.get("fingerprint_id")
        new_type = request.data.get("predicted_type")

        if not fingerprint_id or not new_type:
            return error_response(
                "Required: fingerprint_id, predicted_type",
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        valid_types = [
            "document_index", "general_notes", "labour_rates",
            "material_rates", "machinery_rates", "lead_statement",
            "consumption_statement", "plant_list", "garden_work_items",
            "ssr_items", "testing_rates", "unknown",
        ]

        if new_type not in valid_types:
            return error_response(
                f"Invalid type. Must be one of: {', '.join(valid_types)}",
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        try:
            fp = SSRTableFingerprint.objects.get(
                id=fingerprint_id, tenant=tenant
            )
        except SSRTableFingerprint.DoesNotExist:
            return error_response(
                "Fingerprint not found",
                status_code=status.HTTP_404_NOT_FOUND,
            )

        old_type = fp.predicted_type
        fp.predicted_type = new_type
        fp.confidence = 1.0  # Human override = max confidence
        fp.needs_review = False
        fp.metadata = fp.metadata or {}
        fp.metadata["human_override"] = True
        fp.metadata["previous_type"] = old_type
        fp.metadata["overridden_by"] = request.user.id
        from django.utils import timezone
        fp.metadata["overridden_at"] = timezone.now().isoformat()
        fp.save()

        return success_response({
            "id": fp.id,
            "previous_type": old_type,
            "new_type": new_type,
            "message": f"Reclassified from '{old_type}' to '{new_type}'",
        })

class SSRCanonicalTableViewSet(TenantScopedViewSetMixin, viewsets.ReadOnlyModelViewSet):
    """
    Read-only access to consolidated canonical tables in a dataset.
    """
    permission_classes = [IsAuthenticated]
    serializer_class = SSRCanonicalTableSerializer

    def get_queryset(self):
        tenant = self.get_tenant()
        dataset_id = self.request.query_params.get("dataset")
        qs = SSRCanonicalTable.objects.filter(tenant=tenant)
        if dataset_id:
            qs = qs.filter(dataset_id=dataset_id)
        return qs.order_by("name")


class SSRCanonicalRowView(TenantScopedViewSetMixin, APIView):
    """
    Paginated rows for a specific canonical table.
    Supports full-text search and filtering across the entire document.
    """
    permission_classes = [IsAuthenticated]
    pagination_class = SSRExplorerPagination

    def get(self, request, table_id):
        tenant = self.get_tenant()

        try:
            table = SSRCanonicalTable.objects.get(id=table_id, tenant=tenant)
        except SSRCanonicalTable.DoesNotExist:
            return error_response(
                "Canonical table not found",
                status_code=status.HTTP_404_NOT_FOUND,
            )

        rows_qs = SSRCanonicalRow.objects.filter(
            tenant=tenant,
            canonical_table=table,
        ).order_by("source_sheet_name", "source_table_index", "source_row_index")

        # Search
        search_query = request.query_params.get("search", "").strip()
        if search_query:
            rows_qs = rows_qs.filter(
                Q(description__icontains=search_query)
                | Q(item_no__icontains=search_query)
                | Q(normalized_data__icontains=search_query)
            )

        # Item No filter
        item_no = request.query_params.get("item_no")
        if item_no:
            rows_qs = rows_qs.filter(item_no__icontains=item_no)

        # Pagination
        limit = int(request.query_params.get("limit", 100))
        offset = int(request.query_params.get("offset", 0))
        limit = min(limit, 1000)

        total_count = rows_qs.count()
        page_rows = rows_qs[offset : offset + limit]

        serializer = SSRCanonicalRowSerializer(page_rows, many=True)

        return paginated_response(
            serializer.data,
            total_count=total_count,
        )
