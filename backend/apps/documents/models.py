# backend/apps/documents/models.py
import uuid
from django.db import models

class PDFSourceDocument(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    uploaded_by = models.ForeignKey("user.User", on_delete=models.SET_NULL, null=True, blank=True)
    original_file = models.FileField(upload_to="pdf_uploads/")
    file_name = models.CharField(max_length=512, blank=True, null=True)
    file_type = models.CharField(max_length=50, default="pdf")
    status = models.CharField(max_length=50, default="pending")
    page_count = models.IntegerField(default=0)
    extraction_method = models.CharField(max_length=50, blank=True, null=True)
    metadata = models.JSONField(default=dict)
    error_message = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'pdf_source_document'

class PDFExtractedPage(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="pages")
    page_number = models.IntegerField()
    raw_text = models.TextField(blank=True, null=True)
    markdown_text = models.TextField(blank=True, null=True)
    layout_blocks = models.JSONField(default=list)
    extraction_method = models.CharField(max_length=50, blank=True, null=True)
    ocr_used = models.BooleanField(default=False)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'pdf_extracted_page'
        unique_together = ["document", "page_number"]

class PDFExtractedTable(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="tables")
    page = models.ForeignKey(PDFExtractedPage, on_delete=models.CASCADE, related_name="tables")
    table_index = models.IntegerField()
    extraction_method = models.CharField(max_length=50, blank=True, null=True)
    raw_table = models.JSONField(default=list)
    raw_cells = models.JSONField(default=list)
    bbox = models.JSONField(default=dict)
    detected_headers = models.JSONField(default=list)
    flattened_headers = models.JSONField(default=list)
    inferred_schema = models.JSONField(default=dict)
    row_count = models.IntegerField(default=0)
    column_count = models.IntegerField(default=0)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'pdf_extracted_table'
        unique_together = ["page", "table_index"]

class PDFExtractedRow(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="rows")
    page = models.ForeignKey(PDFExtractedPage, on_delete=models.CASCADE, related_name="extracted_rows")
    table = models.ForeignKey(PDFExtractedTable, on_delete=models.CASCADE, related_name="rows")
    row_index = models.IntegerField()
    raw_row = models.JSONField(default=dict)
    normalized_row = models.JSONField(default=dict)
    row_type = models.CharField(max_length=50, default="data")
    row_hash = models.CharField(max_length=128, db_index=True)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'pdf_extracted_row'
        unique_together = ["table", "row_index"]

class DynamicTableSchema(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="schemas")
    schema_name = models.CharField(max_length=255)
    schema_signature = models.CharField(max_length=128, db_index=True)
    column_definitions = models.JSONField(default=dict)
    header_groups = models.JSONField(default=list)
    detected_table_type = models.CharField(max_length=100, blank=True, null=True)
    confidence = models.FloatField(default=0.0)
    sample_rows = models.JSONField(default=list)
    source_tables = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'dynamic_table_schema'
        unique_together = ["document", "schema_signature"]

class DynamicCanonicalTable(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="canonical_tables")
    name = models.CharField(max_length=255)
    table_type = models.CharField(max_length=100, blank=True, null=True)
    schema_signature = models.CharField(max_length=128, db_index=True)
    canonical_schema = models.JSONField(default=dict)
    column_map = models.JSONField(default=dict)
    source_table_ids = models.JSONField(default=list)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'dynamic_canonical_table'
        unique_together = ["document", "schema_signature"]

class DynamicHeaderGroup(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="header_groups")
    canonical_table = models.ForeignKey(DynamicCanonicalTable, on_delete=models.CASCADE, related_name="header_groups")
    source_page_number = models.IntegerField(default=0)
    source_table_index = models.IntegerField(default=0)
    header_rows = models.JSONField(default=list)
    flattened_headers = models.JSONField(default=list)
    normalized_header_map = models.JSONField(default=dict)
    header_signature = models.CharField(max_length=128, db_index=True)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'dynamic_header_group'
        unique_together = ["canonical_table", "header_signature"]

class DynamicCanonicalRow(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="canonical_rows")
    canonical_table = models.ForeignKey(DynamicCanonicalTable, on_delete=models.CASCADE, related_name="rows")
    header_group = models.ForeignKey(DynamicHeaderGroup, on_delete=models.SET_NULL, null=True, blank=True, related_name="rows")
    source_page_number = models.IntegerField(default=0)
    source_table_index = models.IntegerField(default=0)
    source_row_index = models.IntegerField(default=0)
    raw_row = models.JSONField(default=dict)
    normalized_row = models.JSONField(default=dict)
    promoted_fields = models.JSONField(default=dict)
    row_signature = models.CharField(max_length=128, db_index=True)
    row_hash = models.CharField(max_length=128, db_index=True)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'dynamic_canonical_row'
        unique_together = ["canonical_table", "row_signature"]
