from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.documents.models import (
    PDFSourceDocument,
    PDFExtractedPage,
    PDFExtractedTable,
    DynamicTableSchema,
    DynamicCanonicalTable,
    DynamicCanonicalRow
)
from apps.documents.api.serializers import (
    PDFSourceDocumentSerializer,
    PDFExtractedPageSerializer,
    PDFExtractedTableSerializer,
    DynamicTableSchemaSerializer,
    DynamicCanonicalTableSerializer,
    DynamicCanonicalRowSerializer
)
from apps.documents.tasks import process_pdf_document

class PDFDocumentViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = PDFSourceDocument.objects.all()
    serializer_class = PDFSourceDocumentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return PDFSourceDocument.objects.filter(
            tenant=self.get_tenant()
        ).order_by("-created_at")

    def create(self, request, *args, **kwargs):
        file_obj = request.FILES.get("file")
        if not file_obj:
            return error_response("No file provided", status_code=status.HTTP_400_BAD_REQUEST)

        doc = PDFSourceDocument.objects.create(
            tenant=self.get_tenant(),
            original_file=file_obj,
            file_name=file_obj.name,
            status="pending",
            uploaded_by=request.user
        )
        
        process_pdf_document.delay(str(doc.id))
        
        serializer = self.get_serializer(doc)
        return success_response(
            serializer.data,
            message="PDF processing started",
            status_code=status.HTTP_201_CREATED
        )

    @action(detail=True, methods=["get"])
    def status(self, request, pk=None):
        doc = self.get_object()
        return success_response({"status": doc.status, "error": doc.error_message})

    @action(detail=True, methods=["get"])
    def pages(self, request, pk=None):
        doc = self.get_object()
        pages = doc.pages.all()
        serializer = PDFExtractedPageSerializer(pages, many=True)
        return success_response(serializer.data)

    @action(detail=True, methods=["get"])
    def tables(self, request, pk=None):
        doc = self.get_object()
        tables = doc.tables.all()
        serializer = PDFExtractedTableSerializer(tables, many=True)
        return success_response(serializer.data)

    @action(detail=True, methods=["get"])
    def schemas(self, request, pk=None):
        doc = self.get_object()
        schemas = doc.schemas.all()
        serializer = DynamicTableSchemaSerializer(schemas, many=True)
        return success_response(serializer.data)

    @action(detail=True, methods=["get"])
    def canonical_tables(self, request, pk=None):
        doc = self.get_object()
        tables = doc.canonical_tables.all()
        serializer = DynamicCanonicalTableSerializer(tables, many=True)
        return success_response(serializer.data)

class DynamicCanonicalRowViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = DynamicCanonicalRowSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["canonical_table", "header_group", "source_page_number"]

    def get_queryset(self):
        return DynamicCanonicalRow.objects.filter(
            tenant=self.get_tenant()
        ).order_by("source_page_number", "source_table_index", "source_row_index")
