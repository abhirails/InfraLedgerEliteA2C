from django.db import models, transaction
from django.core.exceptions import ValidationError
from django.db.models import JSONField as DjangoJSONField, Sum
from django.core.validators import MinValueValidator
from django.utils import timezone
import uuid, hashlib, json
from decimal import Decimal

class ProjectEstimate(models.Model):
    """Estimate bound to a specific SSR version with immutable locking."""
    ESTIMATE_STATUS = [
        ('draft', 'Draft'), ('submitted', 'Submitted'), ('under_review', 'Under Review'),
        ('approved', 'Approved'), ('locked', 'Locked'), ('rejected', 'Rejected'), ('superseded','Superseded')
    ]

    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    # Identity & version chain
    estimate_number = models.CharField(max_length=100, db_index=True)
    version = models.IntegerField(default=1)
    title = models.CharField(max_length=255)
    location = models.CharField(max_length=255, blank=True)
    department = models.CharField(max_length=100, blank=True)
    estimate_type = models.CharField(max_length=50, blank=True)
    funding_source = models.CharField(max_length=100, blank=True)
    scheme = models.CharField(max_length=255, blank=True)
    
    parent_version = models.ForeignKey('self', null=True, blank=True,
                                      on_delete=models.SET_NULL,
                                      related_name='child_versions')
    version_chain = models.CharField(max_length=500, blank=True)   # CSV of UUIDs

    # SSR binding (critical)
    ssr_version = models.ForeignKey('ssr.SSRVersion', on_delete=models.PROTECT,
                                    related_name='estimates')
    ssr_snapshot = DjangoJSONField(default=dict)          # Immutable snapshot copy
    ssr_checksum = models.CharField(max_length=64, blank=True)

    # State
    status = models.CharField(max_length=20, choices=ESTIMATE_STATUS, default='draft')
    is_locked = models.BooleanField(default=False)         # Once locked => immutable
    lock_reason = models.TextField(blank=True)
    lock_authority = models.CharField(max_length=200, blank=True)

    # Financial aggregates (frozen when locked)
    total_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    labour_cess = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    gst = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    contingency = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    royalty = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    other_charges = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    net_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)

    # FIX: Reference to the financial policy used for this estimate
    # This ensures rate changes don't retroactively affect locked estimates
    financial_policy = models.ForeignKey(
        'core.FinancialPolicy',
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='estimates',
        help_text="Financial policy active at the time of estimate creation",
    )

    # Government sanction fields (optional)
    government_sanction_no = models.CharField(max_length=100, blank=True)
    sanction_date = models.DateField(null=True, blank=True)
    technical_sanction_no = models.CharField(max_length=100, blank=True)

    # Audit
    created_by = models.ForeignKey('user.User', null=True, on_delete=models.SET_NULL,
                                 related_name='created_estimates')
    reviewed_by = models.ForeignKey('user.User', null=True, on_delete=models.SET_NULL,
                                 related_name='reviewed_estimates')
    approved_by = models.ForeignKey('user.User', null=True, on_delete=models.SET_NULL,
                                 related_name='approved_estimates')
    locked_by = models.ForeignKey('user.User', null=True, on_delete=models.SET_NULL,
                                 related_name='locked_estimates')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    locked_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ('tenant','estimate_number','version')
        indexes = [
            models.Index(fields=('tenant','status')),
            models.Index(fields=('tenant','ssr_version')),
            models.Index(fields=('is_locked',)),
            models.Index(fields=('uuid',)),
            models.Index(fields=('version_chain',)),
        ]

    def save(self, *args, **kwargs):
        if not self.version_chain:
            if self.parent_version:
                self.version_chain = f"{self.parent_version.version_chain},{self.uuid}"
            else:
                self.version_chain = str(self.uuid)

        if self.pk and self.is_locked:
            orig = ProjectEstimate.objects.get(pk=self.pk)
            if self._has_critical_changes(orig):
                raise ValidationError("Locked estimate cannot be altered")

            # FIX: Prevent financial_policy change on locked estimates
            if orig.financial_policy_id != self.financial_policy_id:
                raise ValidationError(
                    "Cannot change financial policy on a locked estimate. "
                    "The policy was frozen at approval time to ensure "
                    "reproducible calculations."
                )

        # Auto-assign financial policy on first save if not set
        if not self.pk and not self.financial_policy_id and self.ssr_version_id:
            from apps.core.financial import get_active_policy
            policy = get_active_policy(self.tenant_id, self.ssr_version_id)
            if policy:
                self.financial_policy = policy
            else:
                # FIX: Fail fast if no policy found — critical for financial integrity
                raise ValidationError(
                    f"No active Financial Policy found for tenant '{self.tenant.name}' "
                    f"and SSR version '{self.ssr_version.name}'. "
                    f"Please configure a policy before creating estimates."
                )

        super().save(*args, **kwargs)

    def _has_critical_changes(self, original):
        change_fields = [
            'total_amount', 'net_amount', 'ssr_version', 'ssr_snapshot',
            'labour_cess', 'gst', 'contingency', 'royalty', 'other_charges',
            'financial_policy',  # FIX: Added
        ]
        for f in change_fields:
            if getattr(self, f) != getattr(original, f):
                return True
        return False

    # --------------------------------------------------------------------
    # LOCKING MECHANISM
    # --------------------------------------------------------------------
    def lock_estimate(self, user, authority, reason=''):
        """Move estimate to immutable, locked state."""
        if self.status != 'approved' and self.status != 'locked':
             # Allow re-locking if already locked to update snapshots if needed, 
             # but usually once locked, it's done.
             pass
             
        with transaction.atomic():
            # Build SSR snapshot (deep copy of version snapshot + BOQ items)
            self._create_ssr_snapshot()
            # Generate BOQ & financial snapshots
            boq_snap = self._create_boq_snapshot()
            fin_snap = self._create_financial_snapshot()
            # Mark as locked
            self.is_locked = True
            self.status = 'locked'
            self.lock_reason = reason
            self.lock_authority = authority
            self.locked_by = user
            self.locked_at = timezone.now()
            self.save(update_fields=('is_locked','status','lock_reason','lock_authority',
                                   'locked_by','locked_at'))
            return {'boq_snapshot': boq_snap, 'financial_snapshot': fin_snap}

    def _create_ssr_snapshot(self):
        """Copy SSR version snapshot into estimate for immutability."""
        if not self.ssr_version.snapshot_data:
            # If no snapshot in version, create it now (fallback)
            self.ssr_version._create_snapshot()
            
        self.ssr_snapshot = self.ssr_version.snapshot_data
        self.ssr_checksum = self.ssr_version.checksum
        self.save(update_fields=('ssr_snapshot','ssr_checksum'))

    def _create_boq_snapshot(self):
        """Snapshot of all BOQ items attached to this estimate."""
        snap = {
            'items': [self._serialize_boq_item(item) for item in self.boq_items.all()],
            'totals': {
                'quantity': float(self.boq_items.aggregate(Sum('quantity'))['quantity__sum'] or 0),
                'amount': float(self.total_amount or 0)
            }
        }
        checksum = self._calc_checksum(snap)
        return BOQSnapshot.objects.create(
            tenant=self.tenant,
            estimate=self,
            snapshot_data=snap,
            checksum=checksum,
            created_by=self.locked_by
        )

    def _serialize_boq_item(self, boq_item):
        data = {
            'uuid': str(boq_item.uuid),
            'item_number': boq_item.item_number,
            'description': boq_item.description,
            'unit': boq_item.unit,
            'rate': float(boq_item.rate) if boq_item.rate else None,
            'quantity': float(boq_item.quantity) if boq_item.quantity else None,
            'total_amount': float(boq_item.total_amount) if boq_item.total_amount else None,
            'ssr_reference': {
                'item_code': boq_item.ssr_item.item_code if boq_item.ssr_item else None,
                'ssr_version': self.ssr_version.version_number
            } if boq_item.is_ssr_based else None,
            'rate_breakdown': {
                'labour': float(boq_item.labour_rate) if boq_item.labour_rate else None,
                'material': float(boq_item.material_rate) if boq_item.material_rate else None,
                'machinery': float(boq_item.machinery_rate) if boq_item.machinery_rate else None,
            }
        }
        return data

    def _create_financial_snapshot(self):
        """Snapshot of financial calculations."""
        snap = {
            'base_amount': float(self.total_amount or 0),
            'additions': {
                'labour_cess': float(self.labour_cess or 0),
                'gst': float(self.gst or 0),
                'contingency': float(self.contingency or 0),
                'royalty': float(self.royalty or 0),
                'other_charges': float(self.other_charges or 0),
            },
            'net_amount': float(self.net_amount or 0),
        }
        checksum = self._calc_checksum(snap)
        return FinancialSnapshot.objects.create(
            tenant=self.tenant, estimate=self,
            snapshot_data=snap,
            checksum=checksum,
            created_by=self.locked_by
        )

    @staticmethod
    def _calc_checksum(data):
        txt = json.dumps(data, sort_keys=True, separators=(',', ':')).encode()
        return hashlib.sha256(txt).hexdigest()

    def create_revision(self, new_ssr_version=None, revision_reason=''):
        """Create a new revision (parent‑child chain)."""
        if not self.is_locked:
            raise ValidationError('Only locked estimates may be revised')
        with transaction.atomic():
            new_est = ProjectEstimate.objects.create(
                tenant=self.tenant,
                estimate_number=self.estimate_number,
                version=self.version + 1,
                title=self.title,
                location=self.location,
                department=self.department,
                estimate_type=self.estimate_type,
                funding_source=self.funding_source,
                scheme=self.scheme,
                parent_version=self,
                ssr_version=new_ssr_version or self.ssr_version,
                status='draft',
                created_by=self.locked_by,
            )
            # Copy BOQ items
            for boq_item in self.boq_items.all():
                boq_item.clone_to_estimate(new_est)
            return new_est

    def verify_integrity(self):
        """Run full integrity checks for locked estimates."""
        if not self.is_locked:
            return True, "Estimate is not locked"
        # SSR snapshot integrity
        cur = self._calc_checksum(self.ssr_snapshot)
        ssr_ok = cur == self.ssr_checksum
        # BOQ & financial snapshots
        boq_ok = all(s.verify_integrity() for s in self.boq_snapshots.all())
        fin_ok = all(s.verify_integrity() for s in self.financial_snapshots.all())
        return ssr_ok and boq_ok and fin_ok, "All snapshots verified"

class BOQItem(models.Model):
    """Item belonging to an estimate – may link to SSR."""
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    estimate = models.ForeignKey('ProjectEstimate', on_delete=models.CASCADE,
                               related_name='boq_items')
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    # SSR linkage
    ssr_item = models.ForeignKey('ssr.SSRItem', null=True, blank=True,
                                 on_delete=models.PROTECT,
                                 related_name='boq_links')
    is_ssr_based = models.BooleanField(default=True)

    # Core fields
    item_number = models.CharField(max_length=50)
    description = models.TextField()
    unit = models.CharField(max_length=50)
    rate = models.DecimalField(max_digits=15, decimal_places=2)
    quantity = models.DecimalField(max_digits=15, decimal_places=3,
                                  validators=[MinValueValidator(Decimal('0.001'))])
    total_amount = models.DecimalField(max_digits=20, decimal_places=2)

    # Rate breakdown (captured at approval time)
    labour_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    material_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    machinery_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    original_ssr_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)

    # Immutable flag
    is_rate_locked = models.BooleanField(default=False)
    remarks = models.TextField(blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=('tenant','estimate')),
            models.Index(fields=('tenant','ssr_item')),
        ]

    def clean(self):
        """Validate business rules before save."""
        from apps.core.validators import (
            validate_rate,
            validate_quantity,
            validate_positive_decimal,
            validate_amount_consistency,
        )

        validate_rate(self.rate, "rate")
        validate_quantity(self.quantity, "quantity")
        validate_positive_decimal(self.total_amount, "total_amount")

        # Verify rate × quantity ≈ total_amount
        if self.rate and self.quantity and self.total_amount:
            validate_amount_consistency(
                self.rate, self.quantity, self.total_amount
            )

    def save(self, *args, **kwargs):
        self.clean()  # Enforce validation on every save
        if not self.original_ssr_rate and self.ssr_item and self.ssr_item.rate:
            self.original_ssr_rate = self.ssr_item.rate
        if self.estimate.is_locked and self.pk:
            old = BOQItem.objects.get(pk=self.pk)
            if old.rate != self.rate:
                raise ValidationError('Rate cannot be edited on locked estimate')
        super().save(*args, **kwargs)

    def clone_to_estimate(self, new_estimate):
        """Clone this BOQ item into a new estimate (used for revisions)."""
        return BOQItem.objects.create(
            tenant=self.tenant,
            estimate=new_estimate,
            ssr_item=self.ssr_item,
            is_ssr_based=self.is_ssr_based,
            item_number=self.item_number,
            description=self.description,
            unit=self.unit,
            rate=self.rate,
            quantity=self.quantity,
            total_amount=self.total_amount,
            labour_rate=self.labour_rate,
            material_rate=self.material_rate,
            machinery_rate=self.machinery_rate,
            original_ssr_rate=self.original_ssr_rate,
            is_rate_locked=self.is_rate_locked
        )

class BOQSnapshot(models.Model):
    """Immutable BOQ snapshot for an estimate."""
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    estimate = models.ForeignKey('ProjectEstimate', on_delete=models.CASCADE,
                               related_name='boq_snapshots')
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    snapshot_data = DjangoJSONField(default=dict)   # Full JSON snapshot
    checksum = models.CharField(max_length=64)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey('user.User', null=True, on_delete=models.SET_NULL)

    # FIX: Use protected manager
    from apps.ssr.models import ProtectedDeleteManager
    objects = ProtectedDeleteManager()

    def verify_integrity(self):
        cur = hashlib.sha256(
            json.dumps(self.snapshot_data, sort_keys=True, separators=(',', ':')).encode()
        ).hexdigest()
        return cur == self.checksum

class FinancialSnapshot(models.Model):
    """Immutable financial snapshot."""
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    estimate = models.ForeignKey('ProjectEstimate', on_delete=models.CASCADE,
                               related_name='financial_snapshots')
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    snapshot_data = DjangoJSONField(default=dict)
    checksum = models.CharField(max_length=64)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey('user.User', null=True, on_delete=models.SET_NULL)

    # FIX: Use protected manager
    from apps.ssr.models import ProtectedDeleteManager
    objects = ProtectedDeleteManager()

    def verify_integrity(self):
        cur = hashlib.sha256(
            json.dumps(self.snapshot_data, sort_keys=True, separators=(',', ':')).encode()
        ).hexdigest()
        return cur == self.checksum

class RevisionAudit(models.Model):
    """Record of each revision."""
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    from_estimate = models.ForeignKey('ProjectEstimate', related_name='revision_from',
                                      on_delete=models.CASCADE)
    to_estimate = models.ForeignKey('ProjectEstimate', related_name='revision_to',
                                    on_delete=models.CASCADE)
    ssr_version_changed = models.BooleanField(default=False)
    reason = models.TextField()
    impact_analysis = DjangoJSONField(default=dict, blank=True)

    created_by = models.ForeignKey('user.User', null=True, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=('tenant','from_estimate')),
            models.Index(fields=('tenant','to_estimate')),
        ]

class RevisionRequest(models.Model):
    """Formal revision request workflow."""
    REQUEST_STATUS = [
        ('pending','Pending'), ('under_review','Under Review'), ('approved','Approved'),
        ('rejected','Rejected')
    ]
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    estimate = models.ForeignKey('ProjectEstimate', on_delete=models.CASCADE,
                               related_name='revision_requests')
    requested_by = models.ForeignKey('user.User', on_delete=models.SET_NULL,
                                    null=True, related_name='revision_requests')
    reason = models.TextField()
    proposed_ssr_version = models.ForeignKey('ssr.SSRVersion', null=True,
                                            blank=True, on_delete=models.SET_NULL)
    status = models.CharField(max_length=20, choices=REQUEST_STATUS,
                              default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    rejected_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        indexes = [
            models.Index(fields=('tenant','status')),
            models.Index(fields=('requested_by',)),
        ]

class QuantityCalculation(models.Model):
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    boq_item = models.ForeignKey('BOQItem', on_delete=models.CASCADE, related_name='calculations')
    calculation_number = models.CharField(max_length=50)
    description = models.TextField()
    formula = models.TextField()
    dimensions = DjangoJSONField(default=dict)
    quantity = models.DecimalField(max_digits=15, decimal_places=3)
    unit = models.CharField(max_length=50)
    verified_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, blank=True)
    verification_date = models.DateTimeField(null=True, blank=True)
    verification_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class RateAnalysis(models.Model):
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    boq_item = models.OneToOneField('BOQItem', on_delete=models.CASCADE, related_name='rate_analysis')
    material_components = DjangoJSONField(default=list)
    labour_components = DjangoJSONField(default=list)
    machinery_components = DjangoJSONField(default=list)
    other_components = DjangoJSONField(default=list)
    material_cost = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    labour_cost = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    machinery_cost = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    other_cost = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    total_cost = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    ssr_reference = models.CharField(max_length=100, blank=True)
    market_survey = DjangoJSONField(default=dict, blank=True)
    approved_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, blank=True)
    approval_date = models.DateTimeField(null=True, blank=True)
    approval_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class EstimateDocument(models.Model):
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    estimate = models.ForeignKey('ProjectEstimate', on_delete=models.CASCADE, related_name='documents')
    document_type = models.CharField(max_length=50)
    title = models.CharField(max_length=255)
    content = models.TextField(blank=True)
    file = models.FileField(upload_to='estimates/documents/')
    template_used = models.CharField(max_length=100, blank=True)
    generated_at = models.DateTimeField(null=True, blank=True)
    generated_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
