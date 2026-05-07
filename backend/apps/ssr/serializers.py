from rest_framework import serializers
from apps.ssr.models import (
    SSRSourceFile, SSRIngestionTask, SSRMarkdownPage,
    SSRItemStaging, SSRVersion, SSRItem,
    SSRSheet, SSRTableBlock, SSRRow, SSRCell,
    SSRExtractedTable, SSRFileDataset, SSRTableGroup, SSRNormalizedTableRow,
    SSRCanonicalTable, SSRHeaderGroup, SSRCanonicalRow
)

class SSRCanonicalTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRCanonicalTable
        fields = [
            'id', 'dataset', 'name', 'table_type', 
            'canonical_schema', 'column_map', 'confidence', 'created_at'
        ]

class SSRHeaderGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRHeaderGroup
        fields = [
            'id', 'canonical_table', 'source_sheet_name', 'source_table_index',
            'header_rows', 'flattened_headers', 'normalized_header_map',
            'header_signature', 'confidence', 'created_at'
        ]

class SSRCanonicalRowSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRCanonicalRow
        fields = [
            'id', 'dataset', 'canonical_table', 'header_group',
            'source_sheet_name', 'source_table_index', 'source_row_index',
            'item_no', 'description', 'unit', 'rate', 'quantity',
            'raw_row_data', 'normalized_data', 'row_signature', 'row_hash',
            'created_at'
        ]

class SSRSourceFileSerializer(serializers.ModelSerializer):
    # Tenant is injected by the viewset mixin, no need to require it from frontend
    tenant = serializers.PrimaryKeyRelatedField(read_only=True)
    
    class Meta:
        model = SSRSourceFile
        fields = '__all__'
        read_only_fields = ['upload_status', 'uploaded_by', 'uploaded_at', 'processed_at']
        extra_kwargs = {
            'file_name': {'required': False, 'allow_null': True, 'allow_blank': True},
            'file_type': {'required': False, 'allow_null': True, 'allow_blank': True},
            'file_size': {'required': False, 'allow_null': True},
        }

    def validate(self, data):
        # Extract file from file_path (the actual FileField)
        file_obj = data.get('file_path')
        
        if file_obj:
            # Infer file_name if missing
            if not data.get('file_name'):
                data['file_name'] = file_obj.name
            
            # Infer file_size if missing
            if not data.get('file_size'):
                data['file_size'] = file_obj.size
                
            # Infer file_type if missing
            if not data.get('file_type'):
                ext = file_obj.name.split('.')[-1].lower()
                if ext in ['xlsx', 'xls']:
                    data['file_type'] = 'excel'
                elif ext == 'pdf':
                    data['file_type'] = 'pdf'
                else:
                    raise serializers.ValidationError({"file_path": "Unsupported file type. Use Excel or PDF."})

        # Handle extra metadata from frontend
        metadata = data.get('metadata', {})
        for field in ['schedule_type', 'department', 'region', 'version_number', 'effective_from']:
            if field in self.initial_data:
                metadata[field] = self.initial_data[field]
        
        data['metadata'] = metadata
        
        return data

class SSRSourceFileDetailSerializer(serializers.ModelSerializer):
    upload_status_display = serializers.CharField(source='get_upload_status_display', read_only=True)
    file_type_display = serializers.CharField(source='get_file_type_display', read_only=True)
    
    class Meta:
        model = SSRSourceFile
        fields = [
            'id', 'file_name', 'file_type', 'file_type_display', 'file_size',
            'total_pages', 'has_ocr', 'ocr_confidence', 'upload_status',
            'upload_status_display', 'uploaded_by', 'uploaded_at', 'processed_at',
            'metadata'
        ]

class SSRSheetSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRSheet
        fields = [
            'id', 'sheet_name', 'sheet_index', 'max_row', 'max_column',
            'has_merged_cells', 'title_rows', 'header_rows', 'data_rows',
            'footer_rows', 'merged_cells', 'metadata', 'created_at'
        ]

class SSRMarkdownPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRMarkdownPage
        fields = '__all__'

class SSRMarkdownPageDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRMarkdownPage
        fields = [
            'id', 'page_number', 'markdown_content', 'text_content',
            'layout_data', 'table_data', 'page_image', 'ocr_confidence',
            'has_table', 'is_continuation', 'created_at', 'updated_at'
        ]

class SSRTableBlockSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRTableBlock
        fields = [
            'metadata', 'created_at'
        ]

class SSRExtractedTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRExtractedTable
        fields = [
            'id', 'table_index', 'page_number', 'markdown_page', 'title', 'headers', 'rows',
            'raw_markdown', 'row_count', 'column_count', 'confidence',
            'detected_table_type', 'metadata', 'created_at'
        ]

class SSRFileDatasetSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    source_file_name = serializers.CharField(source='source_file.file_name', read_only=True)
    
    class Meta:
        model = SSRFileDataset
        fields = [
            'id', 'source_file', 'source_file_name', 'name', 'description', 
            'status', 'status_display', 'total_tables', 'total_groups', 
            'total_rows', 'schema_catalog', 'ai_summary', 'metadata', 
            'created_by', 'created_at', 'updated_at'
        ]

class SSRTableGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRTableGroup
        fields = [
            'id', 'dataset', 'group_key', 'display_name', 'detected_table_type',
            'canonical_headers', 'header_aliases', 'table_count', 'row_count',
            'confidence', 'ai_reasoning', 'metadata', 'created_at'
        ]

class SSRNormalizedTableRowSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRNormalizedTableRow
        fields = [
            'id', 'dataset', 'table_group', 'page_number', 'table_index', 
            'row_index', 'row_data', 'raw_row_data', 'item_no', 'description', 
            'unit', 'rate', 'confidence', 'validation_errors', 'created_at'
        ]

class SSRRowSerializer(serializers.ModelSerializer):
    cells = serializers.SerializerMethodField()
    
    class Meta:
        model = SSRRow
        fields = [
            'id', 'row_index', 'row_type', 'cells', 'raw_data',
            'metadata', 'created_at'
        ]
    
    def get_cells(self, obj):
        cells = SSRCell.objects.filter(row=obj).order_by('column_index')
        return SSRCellSerializer(cells, many=True).data

class SSRCellSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRCell
        fields = [
            'id', 'cell_index', 'column_index', 'value', 'data_type',
            'is_merged', 'merge_range', 'styles', 'confidence',
            'metadata', 'created_at'
        ]

class SSRIngestionTaskSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    task_type_display = serializers.CharField(source='get_task_type_display', read_only=True)
    
    class Meta:
        model = SSRIngestionTask
        fields = [
            'id', 'task_type', 'task_type_display', 'status', 'status_display',
            'file_name', 'total_items', 'processed_items', 'valid_items',
            'invalid_items', 'options', 'error_log', 'logs', 'result_summary',
            'started_at', 'completed_at', 'created_at'
        ]

class SSRItemStagingSerializer(serializers.ModelSerializer):
    source_file_name = serializers.CharField(source='source_file.file_name', read_only=True)
    sheet_name = serializers.SerializerMethodField()
    page_number = serializers.SerializerMethodField()
    
    class Meta:
        model = SSRItemStaging
        fields = [
            'id', 'item_code', 'description', 'unit', 'rate', 'labour_rate',
            'material_rate', 'machinery_rate', 'category', 'chapter', 'subchapter',
            'raw_row_data', 'normalized_data', 'metadata_json', 'confidence',
            'review_status', 'validation_errors', 'ai_corrections',
            'source_file_name', 'sheet_name', 'page_number', 'created_at', 'updated_at'
        ]

    def get_page_number(self, obj):
        return obj.page.page_number if getattr(obj, "page", None) else None

    def get_sheet_name(self, obj):
        return obj.sheet.sheet_name if getattr(obj, "sheet", None) else None

class SSRVersionSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    schedule_type_display = serializers.CharField(source='get_schedule_type_display', read_only=True)
    uploaded_by_name = serializers.CharField(source='uploaded_by.username', read_only=True)
    approved_by_name = serializers.CharField(source='approved_by.username', read_only=True)
    
    class Meta:
        model = SSRVersion
        fields = [
            'id', 'uuid', 'name', 'version_number', 'version_code',
            'effective_from', 'effective_to', 'department', 'region',
            'schedule_type', 'schedule_type_display', 'status', 'status_display',
            'is_latest', 'is_default', 'government_order_no', 'order_date',
            'validity_period', 'total_items', 'checksum', 'schema_version',
            'uploaded_by', 'uploaded_by_name', 'approved_by', 'approved_by_name',
            'created_at', 'updated_at', 'activated_at', 'archived_at'
        ]
        read_only_fields = ['uuid', 'version_code', 'checksum', 'total_items']

class SSRItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRItem
        fields = [
            'id', 'uuid', 'item_code', 'description', 'unit', 'rate',
            'labour_rate', 'material_rate', 'machinery_rate',
            'category', 'chapter', 'subchapter', 'metadata_json',
            'is_validated', 'validation_errors', 'created_at', 'updated_at'
        ]
        read_only_fields = ['uuid', 'is_validated', 'validation_errors']
