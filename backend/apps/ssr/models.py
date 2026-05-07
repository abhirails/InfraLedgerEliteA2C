from django.db import models, transaction
from django.core.exceptions import ValidationError
from django.db.models import JSONField as DjangoJSONField
from django.utils import timezone
import uuid
import hashlib
import json

# PostgreSQL-only imports — guarded
try:
    from django.contrib.postgres.search import SearchVectorField
    from django.contrib.postgres.indexes import GinIndex
    _HAS_POSTGRES = True
except ImportError:
    _HAS_POSTGRES = False


from apps.core.models import ProtectedDeleteManager


class SSRPromotionBatch(models.Model):
    """Tracks a batch promotion operation from staging to a version."""
    BATCH_STATUS = [
        ("pending", "Pending"),
        ("processing", "Processing"),
        ("completed", "Completed"),
        ("failed", "Failed"),
        ("partial", "Partial"),
    ]

    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    batch_id = models.CharField(max_length=100, unique=True, db_index=True)
    target_version = models.ForeignKey(
        "SSRVersion", on_delete=models.CASCADE, related_name="promotion_batches"
    )
    source_file = models.ForeignKey(
        "SSRSourceFile", on_delete=models.SET_NULL, null=True, blank=True
    )
    triggered_by = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL, null=True, blank=True
    )

    status = models.CharField(max_length=20, choices=BATCH_STATUS, default="pending")
    total_items = models.IntegerField(default=0)
    promoted_count = models.IntegerField(default=0)
    skipped_count = models.IntegerField(default=0)
    error_count = models.IntegerField(default=0)
    result_summary = DjangoJSONField(default=dict, blank=True)

    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "ssr_promotion_batch"
        indexes = [
            models.Index(fields=["tenant", "status"], name="ssr_promo_tenant_status_idx"),
            models.Index(fields=["tenant", "target_version"], name="ssr_promo_tenant_version_idx"),
        ]

    def __str__(self):
        return f"Batch {self.batch_id} → {self.target_version.name}"


class SSRSourceFile(models.Model):
    """Uploaded SSR source file (Excel or PDF)."""
    FILE_TYPES = [("excel", "Excel"), ("pdf", "PDF")]
    UPLOAD_STATUS = [
        ("pending", "Pending"), ("processing", "Processing"),
        ("completed", "Completed"), ("failed", "Failed"),
    ]

    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    file_name = models.CharField(max_length=255)
    file_type = models.CharField(max_length=10, choices=FILE_TYPES)
    file_size = models.BigIntegerField()
    file_path = models.FileField(upload_to="ssr/sources/")
    
    file_checksum = models.CharField(
        max_length=64,
        db_index=True,
        blank=True,
        default="",
        help_text="SHA-256 checksum for duplicate detection",
    )

    total_pages = models.IntegerField(null=True, blank=True)
    has_ocr = models.BooleanField(default=False)
    ocr_confidence = models.FloatField(null=True, blank=True)

    upload_status = models.CharField(
        max_length=20, choices=UPLOAD_STATUS, default="pending"
    )
    uploaded_by = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL, null=True
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)
    processed_at = models.DateTimeField(null=True, blank=True)

    metadata = DjangoJSONField(default=dict, blank=True)

    class Meta:
        db_table = "ssr_source_file"
        indexes = [
            models.Index(fields=["tenant", "upload_status"]),
            models.Index(fields=["tenant", "file_checksum"]),
        ]
        # FIX: Prevent duplicate file uploads per tenant
        # Empty checksums (not yet computed) are excluded via condition
        constraints = [
            models.UniqueConstraint(
                fields=["tenant", "file_checksum"],
                name="unique_file_checksum_per_tenant",
                condition=~models.Q(file_checksum=""),
            ),
        ]

    def __str__(self):
        return self.file_name


class SSRVersion(models.Model):
    """Governed SSR version with immutable snapshots."""
    VERSION_STATUS = [
        ("draft", "Draft"), ("under_review", "Under Review"),
        ("active", "Active"), ("archived", "Archived"),
        ("superseded", "Superseded"), ("rejected", "Rejected"),
    ]

    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    name = models.CharField(max_length=200)
    version_number = models.CharField(max_length=50)
    version_code = models.CharField(max_length=100, unique=True)

    effective_from = models.DateField(null=True, blank=True)
    effective_to = models.DateField(null=True, blank=True)

    department = models.CharField(max_length=200)
    region = models.CharField(max_length=200, blank=True)
    schedule_type = models.CharField(max_length=50, choices=[
        ("ssr", "State Schedule of Rates"),
        ("csr", "Central Schedule of Rates"),
        ("mjp", "MJP Schedule"),
        ("departmental", "Departmental Schedule"),
        ("custom", "Custom"),
    ])

    status = models.CharField(
        max_length=20, choices=VERSION_STATUS, default="draft"
    )
    is_latest = models.BooleanField(default=False)
    is_default = models.BooleanField(default=False)
    base_version = models.ForeignKey(
        "self", on_delete=models.SET_NULL,
        null=True, blank=True, related_name="revisions",
    )

    government_order_no = models.CharField(max_length=100, blank=True)
    order_date = models.DateField(null=True, blank=True)
    validity_period = models.IntegerField(null=True, blank=True)

    total_items = models.IntegerField(default=0)
    checksum = models.CharField(max_length=64, blank=True)
    snapshot_data = DjangoJSONField(default=dict)
    schema_version = models.CharField(max_length=20, default="1.2")

    uploaded_by = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL,
        null=True, related_name="uploaded_ssr_versions",
    )
    reviewed_by = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL,
        null=True, related_name="reviewed_ssr_versions",
    )
    approved_by = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL,
        null=True, related_name="approved_ssr_versions",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    activated_at = models.DateTimeField(null=True, blank=True)
    archived_at = models.DateTimeField(null=True, blank=True)

    # FIX: Use protected manager
    objects = ProtectedDeleteManager()

    class Meta:
        db_table = "ssr_version"
        unique_together = ("tenant", "version_code")
        indexes = [
            models.Index(fields=["tenant", "schedule_type", "department", "status"]),
            models.Index(fields=["effective_from", "effective_to"]),
            models.Index(fields=["uuid"]),
        ]
        ordering = ["-effective_from", "-version_number"]

    def clean(self):
        """Prevent overlapping effective dates for the same scope."""
        from datetime import date
        if not self.effective_from:
            return

        overlaps = SSRVersion.objects.filter(
            tenant=self.tenant,
            schedule_type=self.schedule_type,
            department=self.department,
            region=self.region,
        ).exclude(pk=self.pk)

        for other in overlaps:
            start_a = self.effective_from
            end_a = self.effective_to or date(9999, 12, 31)
            start_b = other.effective_from
            end_b = other.effective_to or date(9999, 12, 31)

            if start_a <= end_b and end_a >= start_b:
                raise ValidationError(
                    f"Date overlap with version '{other.name}' "
                    f"({other.effective_from} to {other.effective_to or 'Future'})."
                )

    def save(self, *args, **kwargs):
        self.clean()
        # Enforce version_code auto-generation
        if not self.version_code:
            base = f"{self.schedule_type}_{self.version_number}_{self.department}_{self.region}"
            self.version_code = base.lower().replace(" ", "_").replace("/", "_")

        # ── IMMUTABILITY: Prevent modification of active/archived versions ──
        if self.pk:
            try:
                original = SSRVersion.objects.get(pk=self.pk)
                if original.status in ("active", "archived", "superseded"):
                    # Only allow status changes, not data changes
                    immutable_fields = [
                        'name', 'version_number', 'version_code',
                        'effective_from', 'effective_to',
                        'department', 'region', 'schedule_type',
                        'government_order_no', 'order_date',
                        'checksum', 'snapshot_data',
                    ]
                    for field in immutable_fields:
                        if getattr(self, field) != getattr(original, field):
                            raise ValidationError(
                                f"Cannot modify '{field}' on {original.status} "
                                f"SSR version. Create a new revision instead."
                            )
            except SSRVersion.DoesNotExist:
                pass  # New object

        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        """
        Prevent deletion of active/archived/superseded versions.
        Only draft/rejected versions can be deleted.
        """
        if self.status in ("active", "archived", "superseded"):
            raise ValidationError(
                f"Cannot delete SSR version in '{self.status}' status. "
                f"Version '{self.name}' is locked and referenced by estimates."
            )
        
        # Also check if any estimates reference this version
        if self.estimates.exists():
            raise ValidationError(
                f"Cannot delete SSR version '{self.name}': "
                f"it is referenced by {self.estimates.count()} estimate(s)."
            )
        
        return super().delete(*args, **kwargs)

    @classmethod
    def bulk_delete_guard(cls, queryset):
        """
        Safety check for bulk delete operations.
        Call before queryset.delete().
        """
        protected = queryset.filter(
            status__in=("active", "archived", "superseded")
        )
        if protected.exists():
            count = protected.count()
            raise ValidationError(
                f"Cannot bulk-delete: {count} version(s) are in "
                f"active/archived/superseded status and cannot be removed."
            )

    def activate(self, user):
        """Activate this version — race-condition safe."""
        with transaction.atomic():
            self._ensure_single_active_safe()
            SSRVersion.objects.select_for_update().filter(
                tenant=self.tenant, schedule_type=self.schedule_type,
                department=self.department, region=self.region, status="active",
            ).exclude(pk=self.pk).update(
                status="archived", is_latest=False, is_default=False, archived_at=timezone.now(),
            )
            self._create_snapshot()
            self.status = "active"
            self.is_latest = True
            self.is_default = True
            self.approved_by = user
            self.activated_at = timezone.now()
            self.save()

    def _ensure_single_active_safe(self):
        conflict = SSRVersion.objects.select_for_update().filter(
            tenant=self.tenant, schedule_type=self.schedule_type,
            department=self.department, region=self.region, status="active",
        ).exclude(pk=self.pk)
        if conflict.exists():
            raise ValidationError(f"Only one active {self.schedule_type} version allowed for {self.department}/{self.region}")

    def _create_snapshot(self):
        items = self.items.all()
        snapshot = {
            "metadata": {
                "uuid": str(self.uuid), "name": self.name, "number": self.version_number,
                "effective_from": self.effective_from.isoformat() if self.effective_from else None,
                "effective_to": self.effective_to.isoformat() if self.effective_to else None,
                "department": self.department, "region": self.region,
                "schedule_type": self.schedule_type, "total_items": items.count(),
                "created_at": timezone.now().isoformat(), "schema_version": self.schema_version,
            },
            "items": [self._serialize_item(it) for it in items],
        }
        self.snapshot_data = snapshot
        self.checksum = self._calc_checksum(snapshot)
        self.total_items = items.count()
        self.save(update_fields=("snapshot_data", "checksum", "total_items"))

    @staticmethod
    def _serialize_item(item):
        return {
            "uuid": str(item.uuid), "item_code": item.item_code, "description": item.description,
            "unit": item.unit, "rates": {
                "total": float(item.rate) if item.rate else None,
                "labour": float(item.labour_rate) if item.labour_rate else None,
                "material": float(item.material_rate) if item.material_rate else None,
                "machinery": float(item.machinery_rate) if item.machinery_rate else None,
            },
            "categorization": {"category": item.category, "chapter": item.chapter, "subchapter": item.subchapter},
        }

    @staticmethod
    def _calc_checksum(data):
        txt = json.dumps(data, sort_keys=True, separators=(",", ":")).encode()
        return hashlib.sha256(txt).hexdigest()

    def verify_integrity(self):
        if not self.snapshot_data: return False, "Missing snapshot data"
        cur = self._calc_checksum(self.snapshot_data)
        return cur == self.checksum, cur


class SSRItem(models.Model):
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    version = models.ForeignKey(SSRVersion, on_delete=models.CASCADE, related_name="items")
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    item_code = models.CharField(max_length=100, db_index=True)
    description = models.TextField()
    unit = models.CharField(max_length=50)
    rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    labour_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    material_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    machinery_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    category = models.CharField(max_length=200, blank=True, db_index=True)
    chapter = models.CharField(max_length=200, blank=True, db_index=True)
    subchapter = models.CharField(max_length=200, blank=True)
    source_file = models.ForeignKey(SSRSourceFile, on_delete=models.SET_NULL, null=True, blank=True)
    sheet = models.ForeignKey("SSRSheet", on_delete=models.SET_NULL, null=True, blank=True)
    page = models.ForeignKey("SSRMarkdownPage", on_delete=models.SET_NULL, null=True, blank=True)
    confidence = models.FloatField(default=1.0)
    created_by = models.ForeignKey("user.User", on_delete=models.SET_NULL, null=True, blank=True)
    raw_row_data = DjangoJSONField(default=dict, blank=True)
    normalized_data = DjangoJSONField(default=dict, blank=True)
    metadata_json = DjangoJSONField(default=dict, blank=True)
    is_validated = models.BooleanField(default=False)
    validation_errors = DjangoJSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # FIX: Use protected manager
    objects = ProtectedDeleteManager()

    class Meta:
        db_table = "ssr_item"
        unique_together = ("tenant", "version", "item_code")
        indexes = [
            models.Index(fields=["tenant", "version", "item_code"]),
            models.Index(fields=["item_code"]), models.Index(fields=["category"]),
            models.Index(fields=["chapter"]), models.Index(fields=["is_validated"]),
        ]

    def save(self, *args, **kwargs):
        # ── IMMUTABILITY: Prevent editing items on active versions ──
        if self.version_id and self.pk:
            # Check if the version is active
            if self.version.status in ("active", "archived", "superseded"):
                # Allow only new items (no pk) or updates to validation fields
                # Block changes to rate, description, etc.
                try:
                    original = SSRItem.objects.get(pk=self.pk)
                    protected_fields = [
                        'item_code', 'description', 'unit',
                        'rate', 'labour_rate', 'material_rate', 'machinery_rate',
                        'category', 'chapter', 'subchapter',
                    ]
                    for field in protected_fields:
                        if getattr(self, field) != getattr(original, field):
                            raise ValidationError(
                                f"Cannot modify '{field}' on item in "
                                f"{self.version.status} SSR version "
                                f"'{self.version.name}'. Create a new version."
                            )
                except SSRItem.DoesNotExist:
                    pass

        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        """
        Prevent deletion of items in active/archived/superseded versions.
        Also prevent deletion if item is referenced by BOQ items.
        """
        if self.version and self.version.status in ("active", "archived", "superseded"):
            raise ValidationError(
                f"Cannot delete items from {self.version.status} SSR version "
                f"'{self.version.name}'. Create a new version instead."
            )

        boq_links = getattr(self, "boq_links", None)
        if boq_links is not None and boq_links.exists():
            raise ValidationError(
                f"Cannot delete SSR item: referenced by {boq_links.count()} BOQ item(s)."
            )

        return super().delete(*args, **kwargs)


    def bulk_delete_guard(cls, queryset):
        """
        Safety check for bulk delete operations.
        Only draft/rejected items in draft versions can be bulk-deleted.
        """
        protected = queryset.filter(
            version__status__in=("active", "archived", "superseded")
        )
        if protected.exists():
            count = protected.count()
            raise ValidationError(
                f"Cannot bulk-delete: {count} item(s) belong to "
                f"active/archived/superseded SSR versions."
            )

    def validate_rates(self):
        errs = []
        if self.rate is None: errs.append("Total rate missing")
        if any([self.labour_rate, self.material_rate, self.machinery_rate]):
            total = sum([v or Decimal("0") for v in [self.labour_rate, self.material_rate, self.machinery_rate]])
            if abs(total - (self.rate or Decimal("0"))) > Decimal("0.01"):
                errs.append("Rate breakdown not equal to total")
        self.validation_errors = errs
        self.is_validated = not errs
        self.save(update_fields=("validation_errors", "is_validated"))
        return self.is_validated


class SSRSheet(models.Model):
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    source_file = models.ForeignKey(SSRSourceFile, on_delete=models.CASCADE)
    sheet_name = models.CharField(max_length=255); sheet_index = models.IntegerField()
    max_row = models.IntegerField(null=True, blank=True); max_column = models.IntegerField(null=True, blank=True)
    has_merged_cells = models.BooleanField(default=False); title_rows = DjangoJSONField(default=list, blank=True)
    header_rows = DjangoJSONField(default=list, blank=True); data_rows = DjangoJSONField(default=list, blank=True)
    footer_rows = DjangoJSONField(default=list, blank=True); merged_cells = DjangoJSONField(default=list, blank=True)
    metadata = DjangoJSONField(default=dict, blank=True); created_at = models.DateTimeField(auto_now_add=True)
    class Meta: db_table = "ssr_sheet"


class SSRMarkdownPage(models.Model):
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    source_file = models.ForeignKey(SSRSourceFile, on_delete=models.CASCADE, related_name="markdown_pages")
    page_number = models.IntegerField()
    markdown_content = models.TextField(blank=True)
    text_content = models.TextField(blank=True)
    table_data = DjangoJSONField(default=list, blank=True)
    layout_data = DjangoJSONField(default=dict, blank=True)
    page_image = models.ImageField(upload_to="ssr/pdf_pages/", null=True, blank=True)
    has_table = models.BooleanField(default=False)
    ocr_confidence = models.FloatField(null=True, blank=True)
    is_continuation = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "ssr_markdown_page"
        unique_together = ("tenant", "source_file", "page_number")
        indexes = [
            models.Index(fields=["tenant", "source_file", "page_number"]),
        ]


class SSRTableBlock(models.Model):
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    page = models.ForeignKey(SSRMarkdownPage, on_delete=models.CASCADE, related_name="tables")
    table_index = models.IntegerField(); start_row = models.IntegerField(); end_row = models.IntegerField()
    start_col = models.IntegerField(); end_col = models.IntegerField(); headers = DjangoJSONField(default=list)
    column_definitions = DjangoJSONField(default=dict); data_rows = DjangoJSONField(default=list)
    confidence = models.FloatField(default=1.0); metadata = DjangoJSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: db_table = "ssr_table_block"


class SSRExtractedTable(models.Model):
    """
    Structured data extracted from Markdown pages.
    Each Markdown page can contain multiple tables.
    """
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    source_file = models.ForeignKey("ssr.SSRSourceFile", on_delete=models.CASCADE)
    markdown_page = models.ForeignKey(
        "ssr.SSRMarkdownPage",
        on_delete=models.CASCADE,
        related_name="extracted_tables",
    )

    page_number = models.IntegerField()
    table_index = models.IntegerField()

    title = models.CharField(max_length=500, blank=True)
    headers = DjangoJSONField(default=list, blank=True)
    rows = DjangoJSONField(default=list, blank=True)
    raw_markdown = models.TextField(blank=True)

    row_count = models.IntegerField(default=0)
    column_count = models.IntegerField(default=0)

    confidence = models.FloatField(default=0.0)
    detected_table_type = models.CharField(max_length=100, blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "ssr_extracted_table"
        unique_together = ("tenant", "source_file", "page_number", "table_index")
        indexes = [
            models.Index(fields=["tenant", "source_file", "page_number"]),
            models.Index(fields=["detected_table_type"]),
        ]

    def __str__(self):
        return f"Table {self.table_index} on Page {self.page_number} ({self.source_file.file_name})"


class SSRTableCandidate(models.Model):
    """
    AI-detected table block from a Markdown page.
    This serves as an intermediate 'proposal' layer before final group consolidation.
    """
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    source_file = models.ForeignKey("ssr.SSRSourceFile", on_delete=models.CASCADE, related_name="ai_candidates")
    page = models.ForeignKey("ssr.SSRMarkdownPage", on_delete=models.CASCADE, related_name="ai_candidates")

    title = models.CharField(max_length=500, blank=True, default="")
    category = models.CharField(max_length=255, blank=True, default="")
    confidence = models.FloatField(default=0.0)

    detected_columns = models.JSONField(default=list, blank=True)
    raw_markdown_block = models.TextField(blank=True, default="")
    ai_response = models.JSONField(default=dict, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "ssr_table_candidate"
        indexes = [
            models.Index(fields=["tenant", "source_file"]),
            models.Index(fields=["category"]),
        ]

    def __str__(self):
        return f"AI Candidate: {self.title or self.category} (Page {self.page.page_number})"


class SSRTableFingerprint(models.Model):
    """
    Analysis layer between raw extracted tables and final dataset groups.

    Purpose:
    - Store table identity features.
    - Predict table type using scoring.
    - Mark uncertain tables for review.
    - Prevent direct wrong grouping.
    """

    tenant = models.ForeignKey(
        "core.Client",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )

    source_file = models.ForeignKey(
        "ssr.SSRSourceFile",
        on_delete=models.CASCADE,
        related_name="table_fingerprints",
    )

    extracted_table = models.OneToOneField(
        "ssr.SSRExtractedTable",
        on_delete=models.CASCADE,
        related_name="fingerprint",
    )

    page_number = models.IntegerField(default=0)
    table_index = models.IntegerField(default=0)

    nearby_title = models.TextField(blank=True)
    normalized_headers = models.JSONField(default=list, blank=True)
    promoted_fields = models.JSONField(default=list, blank=True)
    data_types = models.JSONField(default=list, blank=True)
    content_keywords = models.JSONField(default=list, blank=True)
    row_shape = models.JSONField(default=dict, blank=True)

    predicted_type = models.CharField(max_length=100, default="unknown", db_index=True)
    confidence = models.FloatField(default=0.0)
    scores = models.JSONField(default=dict, blank=True)
    needs_review = models.BooleanField(default=True)

    metadata = models.JSONField(default=dict, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "ssr_table_fingerprint"
        unique_together = ("tenant", "source_file", "extracted_table")
        indexes = [
            models.Index(fields=["tenant", "source_file"]),
            models.Index(fields=["tenant", "source_file", "predicted_type"]),
            models.Index(fields=["needs_review"]),
        ]

    def __str__(self):
        return f"{self.predicted_type} | P{self.page_number} T{self.table_index}"


class SSRRow(models.Model):
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    table = models.ForeignKey(SSRTableBlock, on_delete=models.CASCADE, related_name="rows")
    row_index = models.IntegerField(); row_type = models.CharField(max_length=50, default="data")
    raw_data = DjangoJSONField(default=list); metadata = DjangoJSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: db_table = "ssr_row"


class SSRCell(models.Model):
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    row = models.ForeignKey(SSRRow, on_delete=models.CASCADE, related_name="cells")
    cell_index = models.IntegerField(); column_index = models.IntegerField(); value = models.TextField(blank=True)
    data_type = models.CharField(max_length=50, default="string"); is_merged = models.BooleanField(default=False)
    merge_range = DjangoJSONField(null=True, blank=True); styles = DjangoJSONField(default=dict, blank=True)
    confidence = models.FloatField(default=1.0); metadata = DjangoJSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: db_table = "ssr_cell"


class SSRIngestionTask(models.Model):
    TASK_STATUS = [("pending", "Pending"), ("processing", "Processing"), ("completed", "Completed"), ("failed", "Failed")]
    TASK_TYPES = [("excel", "Excel Ingestion"), ("pdf", "PDF Ingestion"), ("promotion", "Promotion to SSR")]
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    source_file = models.ForeignKey(SSRSourceFile, on_delete=models.CASCADE, null=True, blank=True)
    task_type = models.CharField(max_length=20, choices=TASK_TYPES); status = models.CharField(max_length=20, choices=TASK_STATUS, default="pending")
    file_name = models.CharField(max_length=255, blank=True); total_items = models.IntegerField(default=0)
    processed_items = models.IntegerField(default=0); valid_items = models.IntegerField(default=0)
    invalid_items = models.IntegerField(default=0); options = DjangoJSONField(default=dict, blank=True)
    error_log = DjangoJSONField(default=list, blank=True)
    logs = DjangoJSONField(default=list, blank=True)
    result_summary = DjangoJSONField(default=dict, blank=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: db_table = "ssr_ingestion_task"


class SSRItemStaging(models.Model):
    REVIEW_STATUS = [("pending", "Pending"), ("reviewed", "Reviewed"), ("rejected", "Rejected"), ("promoted", "Promoted")]
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    source_file = models.ForeignKey(SSRSourceFile, on_delete=models.SET_NULL, null=True)
    sheet = models.ForeignKey(SSRSheet, on_delete=models.SET_NULL, null=True, blank=True)
    page = models.ForeignKey(SSRMarkdownPage, on_delete=models.SET_NULL, null=True, blank=True)
    task = models.ForeignKey(SSRIngestionTask, on_delete=models.CASCADE, related_name="staging_items", null=True, blank=True)
    item_code = models.CharField(max_length=100, db_index=True); description = models.TextField(); unit = models.CharField(max_length=50)
    rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    labour_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    material_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    machinery_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    category = models.CharField(max_length=200, blank=True); chapter = models.CharField(max_length=200, blank=True)
    subchapter = models.CharField(max_length=200, blank=True); raw_row_data = DjangoJSONField(default=dict)
    normalized_data = DjangoJSONField(default=dict); metadata_json = DjangoJSONField(default=dict)
    confidence = models.FloatField(default=1.0); review_status = models.CharField(max_length=20, choices=REVIEW_STATUS, default="pending")
    validation_errors = DjangoJSONField(default=list, blank=True); ai_corrections = DjangoJSONField(default=dict, blank=True)
    promotion_batch = models.ForeignKey(
        "SSRPromotionBatch",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="staging_items",
    )
    created_at = models.DateTimeField(auto_now_add=True); updated_at = models.DateTimeField(auto_now=True)
    class Meta: db_table = "ssr_item_staging"; indexes = [models.Index(fields=["tenant", "review_status"])]



class SSRFileDataset(models.Model):
    STATUS_CHOICES = [
        ("draft", "Draft"), ("processing", "Processing"),
        ("ready", "Ready"), ("failed", "Failed"), ("archived", "Archived"),
    ]
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    source_file = models.OneToOneField("ssr.SSRSourceFile", on_delete=models.CASCADE, related_name="dataset")
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")
    total_tables = models.IntegerField(default=0)
    total_groups = models.IntegerField(default=0)
    total_rows = models.IntegerField(default=0)
    schema_catalog = DjangoJSONField(default=dict, blank=True)
    ai_summary = DjangoJSONField(default=dict, blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)
    created_by = models.ForeignKey("user.User", on_delete=models.SET_NULL, null=True, blank=True)
    celery_task_id = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="Celery task ID for the active build, used for cancellation",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "ssr_file_dataset"
        unique_together = ("tenant", "source_file")
        indexes = [
            models.Index(fields=["tenant", "status"]),
            models.Index(fields=["tenant", "source_file"]),
        ]

    def __str__(self):
        return f"Dataset: {self.name} ({self.source_file.file_name})"


class SSRTableGroup(models.Model):
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    dataset = models.ForeignKey(SSRFileDataset, on_delete=models.CASCADE, related_name="groups")
    source_file = models.ForeignKey("ssr.SSRSourceFile", on_delete=models.CASCADE)
    group_key = models.CharField(max_length=100) # e.g. "ssr_items", "labour_rates"
    display_name = models.CharField(max_length=255)
    detected_table_type = models.CharField(max_length=100, blank=True)
    
    canonical_headers = DjangoJSONField(default=list)
    header_aliases = DjangoJSONField(default=dict)
    
    # NEW: Architectural fields for ingestion pipeline tracking
    source_table_ids = DjangoJSONField(default=list, blank=True)
    canonical_schema = DjangoJSONField(default=dict, blank=True)
    schema_catalog = DjangoJSONField(default=dict, blank=True)
    header_signature = models.CharField(max_length=255, blank=True)
    classification_reason = models.TextField(blank=True)

    table_count = models.IntegerField(default=0)
    row_count = models.IntegerField(default=0)
    confidence = models.FloatField(default=0.0)
    ai_reasoning = models.TextField(blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "ssr_table_group"
        unique_together = ("tenant", "dataset", "group_key")
        indexes = [
            models.Index(fields=["tenant", "dataset", "group_key"]),
            models.Index(fields=["detected_table_type"]),
        ]

    def __str__(self):
        return f"{self.display_name} ({self.dataset.name})"


class SSRNormalizedTableRow(models.Model):
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    dataset = models.ForeignKey(SSRFileDataset, on_delete=models.CASCADE, related_name="rows")
    source_file = models.ForeignKey("ssr.SSRSourceFile", on_delete=models.CASCADE)
    table_group = models.ForeignKey(SSRTableGroup, on_delete=models.SET_NULL, null=True, blank=True, related_name="rows")
    table_candidate = models.ForeignKey(
        SSRTableCandidate, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name="normalized_rows"
    )
    extracted_table = models.ForeignKey("ssr.SSRExtractedTable", on_delete=models.SET_NULL, null=True, blank=True)
    
    page_number = models.IntegerField()
    table_index = models.IntegerField()
    row_index = models.IntegerField()
    
    row_data = DjangoJSONField(default=dict) # Normalized data
    raw_row_data = DjangoJSONField(default=dict) # Original data
    
    item_no = models.CharField(max_length=100, blank=True, db_index=True)
    description = models.TextField(blank=True)
    unit = models.CharField(max_length=50, blank=True)
    rate = models.DecimalField(max_digits=20, decimal_places=4, null=True, blank=True)
    quantity = models.DecimalField(max_digits=20, decimal_places=4, null=True, blank=True)
    amount = models.DecimalField(max_digits=20, decimal_places=4, null=True, blank=True)
    
    row_hash = models.CharField(max_length=64, db_index=True)
    confidence = models.FloatField(default=0.0)
    validation_errors = DjangoJSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "ssr_normalized_table_row"
        unique_together = ("tenant", "dataset", "table_group", "row_hash")
        indexes = [
            models.Index(fields=["tenant", "dataset", "table_group"]),
            models.Index(fields=["tenant", "source_file"]),
            models.Index(fields=["item_no"]),
        ]


from django.conf import settings
_db_engine = settings.DATABASES.get("default", {}).get("ENGINE", "")
if "postgresql" in _db_engine or "postgis" in _db_engine:
    try:
        from django.contrib.postgres.search import SearchVectorField; from django.contrib.postgres.indexes import GinIndex
        SSRItem.add_to_class("search_vector", SearchVectorField(null=True))
        _existing_indexes = list(SSRItem._meta.indexes)
        _existing_indexes.append(GinIndex(fields=["search_vector"], name="ssr_item_search_gin"))
        SSRItem._meta.indexes = _existing_indexes
        
        # Add search vector for normalized rows too
        SSRNormalizedTableRow.add_to_class("search_vector", SearchVectorField(null=True))
        _row_indexes = list(SSRNormalizedTableRow._meta.indexes)
        _row_indexes.append(GinIndex(fields=["search_vector"], name="ssr_norm_row_search_gin"))
        SSRNormalizedTableRow._meta.indexes = _row_indexes
    except ImportError: pass

class SSRCanonicalTable(models.Model):
    """
    Consolidated logical table (e.g. All 'SSR Items' across a document).
    """
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    dataset = models.ForeignKey(SSRFileDataset, on_delete=models.CASCADE, related_name="canonical_tables")

    name = models.CharField(max_length=255)
    table_type = models.CharField(max_length=100) # ssr_items, material_rates, etc.

    canonical_schema = models.JSONField(default=dict)
    column_map = models.JSONField(default=dict)

    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'ssr_canonical_table'
        unique_together = [('tenant', 'dataset', 'table_type')]

class SSRHeaderGroup(models.Model):
    """
    Groups rows by their original physical header structure.
    """
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    dataset = models.ForeignKey(SSRFileDataset, on_delete=models.CASCADE)
    canonical_table = models.ForeignKey(
        SSRCanonicalTable, 
        on_delete=models.CASCADE, 
        related_name="header_groups"
    )

    source_sheet_name = models.CharField(max_length=255, blank=True, null=True)
    source_table_index = models.IntegerField(default=0)

    header_rows = models.JSONField(default=list)
    flattened_headers = models.JSONField(default=list)
    normalized_header_map = models.JSONField(default=dict)

    header_signature = models.CharField(max_length=128, db_index=True)
    confidence = models.FloatField(default=0.0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'ssr_header_group'
        unique_together = [('tenant', 'dataset', 'canonical_table', 'header_signature')]

class SSRCanonicalRow(models.Model):
    """
    Normalized data row consolidated into a canonical table.
    """
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    dataset = models.ForeignKey(SSRFileDataset, on_delete=models.CASCADE, related_name="canonical_rows")

    canonical_table = models.ForeignKey(
        SSRCanonicalTable, 
        on_delete=models.CASCADE, 
        related_name="rows"
    )

    header_group = models.ForeignKey(
        SSRHeaderGroup, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name="rows"
    )

    source_sheet_name = models.CharField(max_length=255, blank=True, null=True)
    source_table_index = models.IntegerField(default=0)
    source_row_index = models.IntegerField(default=0)

    # Core normalized fields
    item_no = models.CharField(max_length=100, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    unit = models.CharField(max_length=100, blank=True, null=True)
    rate = models.DecimalField(max_digits=20, decimal_places=4, null=True, blank=True)
    quantity = models.DecimalField(max_digits=20, decimal_places=4, null=True, blank=True)

    raw_row_data = models.JSONField(default=dict)
    normalized_data = models.JSONField(default=dict)

    # Unique signature for deduplication
    row_signature = models.CharField(max_length=128, db_index=True)
    row_hash = models.CharField(max_length=128, db_index=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'ssr_canonical_row'
        unique_together = [('tenant', 'dataset', 'canonical_table', 'row_signature')]
