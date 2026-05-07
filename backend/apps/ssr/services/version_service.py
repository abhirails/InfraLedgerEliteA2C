from django.db import transaction
from django.core.exceptions import ValidationError
from django.utils import timezone
from apps.ssr.models import SSRVersion, SSRItem
from apps.estimator.models import ProjectEstimate

class SSRVersionService:
    
    @transaction.atomic
    def create_new_version(self, tenant, source_version, new_version_data, user):
        """Create a new SSR version based on an existing one"""
        if SSRVersion.objects.filter(
            tenant=tenant, 
            version_code=new_version_data['version_code']
        ).exists():
            raise ValidationError("Version code already exists")
        
        new_version = SSRVersion.objects.create(
            tenant=tenant,
            name=new_version_data['name'],
            version_number=new_version_data['version_number'],
            version_code=new_version_data['version_code'],
            effective_from=new_version_data['effective_from'],
            effective_to=new_version_data.get('effective_to'),
            department=new_version_data['department'],
            region=new_version_data.get('region', ''),
            schedule_type=new_version_data['schedule_type'],
            base_version=source_version,
            uploaded_by=user,
            status='draft'
        )
        
        self._copy_ssr_items(source_version, new_version)
        return new_version
    
    def _copy_ssr_items(self, source_version, target_version):
        """Copy SSR items from source to target version"""
        items_to_create = []
        validation_errors = []

        for source_item in source_version.items.all():
            new_item = SSRItem(
                tenant=source_item.tenant,
                version=target_version,
                source_file=source_item.source_file,
                sheet=source_item.sheet,
                page=source_item.page,
                item_code=source_item.item_code,
                description=source_item.description,
                unit=source_item.unit,
                rate=source_item.rate,
                labour_rate=source_item.labour_rate,
                material_rate=source_item.material_rate,
                machinery_rate=source_item.machinery_rate,
                category=source_item.category,
                chapter=source_item.chapter,
                subchapter=source_item.subchapter,
                raw_row_data=source_item.raw_row_data,
                normalized_data=source_item.normalized_data,
                metadata_json=source_item.metadata_json,
                confidence=source_item.confidence,
            )

            # FIX: Validate before adding to bulk batch
            try:
                new_item.full_clean()
            except ValidationError as e:
                validation_errors.append({
                    "item_code": source_item.item_code,
                    "errors": str(e),
                })
                continue

            items_to_create.append(new_item)

        if validation_errors:
            import logging
            logger = logging.getLogger(__name__)
            logger.warning(
                "Skipped %d items due to validation errors during version copy",
                len(validation_errors),
            )

        batch_size = 500
        for i in range(0, len(items_to_create), batch_size):
            SSRItem.objects.bulk_create(items_to_create[i:i + batch_size])

        target_version.total_items = len(items_to_create)
        target_version.save()

    @transaction.atomic
    def activate_version(self, version, user):
        """Activate an SSR version and archive previous ones"""
        version.activate(user)
        
    def get_available_versions(self, tenant, schedule_type=None, department=None):
        """Get active SSR versions"""
        queryset = SSRVersion.objects.filter(tenant=tenant, status='active')
        if schedule_type:
            queryset = queryset.filter(schedule_type=schedule_type)
        if department:
            queryset = queryset.filter(department=department)
        return queryset

class EstimateVersioningService:
    def create_estimate_revision(self, original_estimate, new_ssr_version, user, revision_notes):
        if not original_estimate.is_locked:
            raise ValidationError("Only locked estimates can be revised")
        
        new_estimate = original_estimate.create_revision(new_ssr_version)
        # Handle revision audit
        from apps.estimator.models import RevisionAudit
        RevisionAudit.objects.create(
            tenant=original_estimate.tenant,
            from_estimate=original_estimate,
            to_estimate=new_estimate,
            ssr_version_changed=(new_ssr_version is not None and new_ssr_version != original_estimate.ssr_version),
            reason=revision_notes,
            created_by=user
        )
        return new_estimate
