# backend/apps/documents/api/serializers.py
from rest_framework import serializers
from apps.documents.models import (
    PDFSourceDocument,
    PDFExtractedPage,
    PDFExtractedTable,
    DynamicTableSchema,
    DynamicCanonicalTable,
    DynamicCanonicalRow
)

class PDFSourceDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PDFSourceDocument
        fields = ["id", "file_name", "status", "page_count", "error_message", "created_at"]

class PDFExtractedPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PDFExtractedPage
        fields = ["id", "page_number", "raw_text", "ocr_used", "confidence"]

class PDFExtractedTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = PDFExtractedTable
        fields = ["id", "table_index", "flattened_headers", "inferred_schema", "confidence"]

class DynamicTableSchemaSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicTableSchema
        fields = ["id", "schema_name", "column_definitions", "confidence"]

class DynamicCanonicalTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicCanonicalTable
        fields = ["id", "name", "table_type", "canonical_schema", "confidence"]

class DynamicCanonicalRowSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicCanonicalRow
        fields = [
            "id", 
            "source_page_number", 
            "source_table_index", 
            "source_row_index",
            "raw_row", 
            "normalized_row", 
            "promoted_fields", 
            "confidence"
        ]
