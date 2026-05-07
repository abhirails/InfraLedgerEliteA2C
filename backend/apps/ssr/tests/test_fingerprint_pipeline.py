"""
apps/ssr/tests/test_fingerprint_pipeline.py

End-to-End Test for the SSR Fingerprint & Promotion Pipeline.
Tests the flow from ExtractedTable -> Fingerprint -> Dataset -> Staging -> Canonical Item.
"""

import pytest
from decimal import Decimal
from django.urls import reverse
from rest_framework import status

from apps.ssr.models import (
    SSRSourceFile, SSRExtractedTable, SSRTableFingerprint,
    SSRFileDataset, SSRItemStaging, SSRVersion, SSRItem
)
from apps.ssr.services.file_dataset_service import FileDatasetService
from apps.ssr.services.promotion_service import PromotionService


@pytest.mark.django_db
class TestSSRPipeline:
    """
    Tests the full engineering pipeline for SSR ingestion and promotion.
    """

    def setup_method(self):
        from apps.core.models import Client
        from apps.user.models import User
        
        self.tenant = Client.objects.create(
            name="Test Engineering Corp",
            schema_name="test_eng",
            subdomain="test-eng",
        )
        self.user = User.objects.create_user(
            username="engineer@test.com",
            email="engineer@test.com",
            password="password123",
            tenant=self.tenant,
            role="ADMIN",
        )
        self.source_file = SSRSourceFile.objects.create(
            tenant=self.tenant,
            file_name="ssr_test.pdf",
            file_type="pdf",
            file_size=1024,
            upload_status="completed",
        )
        self.version = SSRVersion.objects.create(
            tenant=self.tenant,
            name="SSR 2026 v1",
            version_number="1.0",
            department="PWD",
            status="draft",
        )

    def test_full_pipeline_flow(self):
        """
        E2E Test: Raw Extraction -> Dataset -> Promotion
        """
        # 1. Simulate Raw Extraction
        table = SSRExtractedTable.objects.create(
            tenant=self.tenant,
            source_file=self.source_file,
            page_number=1,
            table_index=0,
            headers=["Item Code", "Description", "Unit", "Rate"],
            rows=[
                ["1.1", "Excavation in soft soil", "cum", "450.00"],
                ["1.2", "Excavation in hard soil", "cum", "650.00"],
            ],
            confidence=0.95,
        )

        # 2. Build Dataset (triggers fingerprinting & normalization)
        service = FileDatasetService()
        dataset = service.build_dataset(
            source_file_id=self.source_file.id,
            tenant=self.tenant,
            user_id=self.user.id,
        )

        # Verify Dataset State
        assert dataset.status == "ready"
        assert dataset.total_groups > 0
        assert SSRItemStaging.objects.filter(tenant=self.tenant).count() == 2

        # 3. Verify Fingerprint Creation
        fingerprint = SSRTableFingerprint.objects.get(extracted_table=table)
        assert fingerprint.predicted_type == "ssr_items"
        assert fingerprint.confidence > 0.8

        # 4. Perform Human Review (mark one as reviewed)
        staging_item = SSRItemStaging.objects.filter(
            tenant=self.tenant, 
            item_code="1.1"
        ).first()
        staging_item.review_status = "reviewed"
        staging_item.save()

        # 5. Promote to Canonical SSR
        promo_service = PromotionService()
        result = promo_service.bulk_promote_staging_items(
            staging_ids=[staging_item.id],
            version_id=self.version.id,
            tenant_id=self.tenant.id,
            user_id=self.user.id,
        )

        # Verify Promotion Results
        assert result["promoted"] == 1
        assert SSRItem.objects.filter(version=self.version).count() == 1
        
        canonical_item = SSRItem.objects.get(version=self.version, item_code="1.1")
        assert canonical_item.rate == Decimal("450.00")
        assert canonical_item.description == "Excavation in soft soil"

        # Verify Staging Status Update
        staging_item.refresh_from_db()
        assert staging_item.review_status == "promoted"

    def test_promotion_uniqueness_guard(self):
        """
        Verify that promoting the same item twice is blocked.
        """
        # Create staging item
        staging = SSRItemStaging.objects.create(
            tenant=self.tenant,
            source_file=self.source_file,
            item_code="DUP-101",
            description="Duplicate Item",
            unit="nos",
            rate=Decimal("100.00"),
            review_status="reviewed",
        )

        promo_service = PromotionService()
        
        # First promotion
        res1 = promo_service.bulk_promote_staging_items(
            staging_ids=[staging.id],
            version_id=self.version.id,
            tenant_id=self.tenant.id,
            user_id=self.user.id,
        )
        assert res1["promoted"] == 1

        # Second promotion (same item_code)
        # We need a new staging ID with same code to test duplicate detection
        staging2 = SSRItemStaging.objects.create(
            tenant=self.tenant,
            source_file=self.source_file,
            item_code="DUP-101",
            description="Duplicate Item - Try 2",
            unit="nos",
            rate=Decimal("110.00"),
            review_status="reviewed",
        )

        res2 = promo_service.bulk_promote_staging_items(
            staging_ids=[staging2.id],
            version_id=self.version.id,
            tenant_id=self.tenant.id,
            user_id=self.user.id,
        )
        
        assert res2["promoted"] == 0
        assert len(res2["skipped_duplicates"]) == 1
        assert SSRItem.objects.filter(version=self.version, item_code="DUP-101").count() == 1

    def test_version_immutability_guard(self):
        """
        Verify that items cannot be promoted into active versions.
        """
        self.version.status = "active"
        self.version.save()

        staging = SSRItemStaging.objects.create(
            tenant=self.tenant,
            item_code="LOCKED-01",
            description="Locked Item",
            unit="nos",
            review_status="reviewed",
        )

        promo_service = PromotionService()
        
        with pytest.raises(Exception) as exc:
            promo_service.bulk_promote_staging_items(
                staging_ids=[staging.id],
                version_id=self.version.id,
                tenant_id=self.tenant.id,
                user_id=self.user.id,
            )
        
        assert "Only 'draft' or 'under_review' versions accept new items" in str(exc.value)
