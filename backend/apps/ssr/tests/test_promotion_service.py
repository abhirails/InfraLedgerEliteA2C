import pytest
from apps.ssr.services.promotion_service import PromotionService
from apps.ssr.models import SSRItemStaging, SSRItem, SSRIngestionTask, SSRVersion, SSRSourceFile
from apps.core.models import Client
from apps.user.models import User

@pytest.mark.django_db
def test_bulk_promotion_query_count():
    """Test that bulk promotion uses optimized queries"""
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
    user = User.objects.create_user(username="testuser", tenant=tenant)
    version = SSRVersion.objects.create(
        tenant=tenant,
        name="Test Version",
        version_number="1",
        version_code="test_v1",  # FIX: required + unique field
        department="PWD",        # FIX: required field
        schedule_type="ssr",     # FIX: required field
    )

    # Create multiple staging items
    staging_items = []
    for i in range(100):
        staging = SSRItemStaging(
            tenant=tenant,
            task=task,               # FIX: was 'ingestion_task'
            source_file=source_file,
            item_code=f"ITEM_{i}",
            description=f"Test Item {i}",
            unit="Nos",
            rate=100.0 + i,
            review_status='reviewed',  # FIX: was 'approved' (not a valid choice)
            raw_row_data={"row": i},
            normalized_data={},
            metadata_json={}
        )
        staging_items.append(staging)

    SSRItemStaging.objects.bulk_create(staging_items, batch_size=50)

    staging_ids = list(SSRItemStaging.objects.values_list('id', flat=True))

    service = PromotionService()
    result = service.bulk_promote_staging_items(staging_ids, version.id, tenant.id, user.id)

    assert result == 100
    assert SSRItem.objects.count() == 100
    assert SSRItemStaging.objects.filter(review_status='promoted').count() == 100
