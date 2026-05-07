import pytest
from apps.ssr.models import SSRItemStaging, SSRIngestionTask, SSRSourceFile
from apps.core.models import Client

@pytest.mark.django_db
def test_ssr_item_staging_default_json_values():
    """Test that SSRItemStaging handles JSON fields with default values"""
    tenant = Client.objects.create(name="Test Tenant", schema_name="test")
    source_file = SSRSourceFile.objects.create(
        tenant=tenant,
        file_name="test.xlsx",
        file_type="excel",
        file_size=1024,
    )
    task = SSRIngestionTask.objects.create(
        tenant=tenant,
        file_name="test.xlsx",
        task_type="excel",
    )

    # FIX: Use 'task' field (not 'ingestion_task')
    # FIX: SSRItemStaging requires item_code, description, unit
    staging = SSRItemStaging.objects.create(
        tenant=tenant,
        task=task,              # FIX: was 'ingestion_task'
        source_file=source_file,
        item_code="TEST-001",   # FIX: required field
        description="Test item", # FIX: required field
        unit="Nos",              # FIX: required field
        raw_row_data={},
        normalized_data={},
        metadata_json={},
        validation_errors=[],
        ai_corrections={}
    )

    assert staging.raw_row_data == {}
    assert staging.normalized_data == {}
    assert staging.metadata_json == {}
    assert staging.validation_errors == []
    assert staging.ai_corrections == {}
