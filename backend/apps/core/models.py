"""
apps/core/models.py

THE single source of truth for multi-tenancy.
Every FK in the entire system points to core.Client.
The apps.tenant app is retained only as a thin re-export shim
for backward-compatible import paths.
"""

from django.db import models, transaction
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
from decimal import Decimal
from django.utils import timezone
import logging
import threading

logger = logging.getLogger(__name__)


class ProtectedDeleteManager(models.Manager):
    """
    Manager that prevents bulk .delete() on protected models.
    """

    def delete(self):
        """Block queryset.delete() entirely."""
        raise ValidationError(
            "Bulk deletion is not allowed on this protected model."
        )


class Client(models.Model):
    """
    Unified Tenant model.
    Represents an organization (municipal corporation, PWD division, etc.)
    with strict data isolation via foreign-key filtering.
    """

    TIER_CHOICES = [
        ("free", "Free"),
        ("basic", "Basic"),
        ("professional", "Professional"),
        ("enterprise", "Enterprise"),
    ]

    name = models.CharField(max_length=255)
    schema_name = models.CharField(max_length=63, unique=True, db_index=True)

    tier = models.CharField(max_length=20, choices=TIER_CHOICES, default="basic")
    daily_ai_cost_limit = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=100.00,
        validators=[MinValueValidator(Decimal("0.00"))],
    )
    is_active = models.BooleanField(default=True)
    is_default = models.BooleanField(default=False)

    # FIX: Organization-wide financial safety settings
    is_overbilling_allowed = models.BooleanField(
        default=False,
        help_text="Allow MBs to exceed estimated quantities from Work Order",
    )
    allow_unjustified_non_ssr = models.BooleanField(
        default=False,
        help_text="Allow non-SSR items without mandatory remarks/justification",
    )

    created_by_id = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "core_client"
        indexes = [
            models.Index(fields=["schema_name"], name="core_client_schema_idx"),
            models.Index(fields=["is_default"], name="core_client_default_idx"),
            models.Index(fields=["is_active"], name="core_client_active_idx"),
        ]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if self.is_default:
            Client.objects.filter(is_default=True).exclude(pk=self.pk).update(
                is_default=False
            )
        super().save(*args, **kwargs)


class Domain(models.Model):
    """Maps a domain/subdomain to a Client (tenant)."""

    domain = models.CharField(max_length=255, unique=True, db_index=True)
    tenant = models.ForeignKey(
        Client, on_delete=models.CASCADE, related_name="domains"
    )
    is_primary = models.BooleanField(default=True)

    class Meta:
        db_table = "core_domain"

    def __str__(self):
        return self.domain


class FinancialPolicy(models.Model):
    """
    Versioned financial rates tied to an SSR version or date range.
    
    When government rules change (e.g., GST from 18% to 20%),
    create a new FinancialPolicy. Old estimates retain their
    original rates because they reference the policy that was
    active at the time of creation.
    """
    tenant = models.ForeignKey(
        Client, on_delete=models.CASCADE, related_name="financial_policies"
    )
    name = models.CharField(max_length=200)
    
    # Scope: which SSR version or date range this policy applies to
    ssr_version = models.ForeignKey(
        "ssr.SSRVersion",
        on_delete=models.SET_NULL,
        null=True, blank=True,
        help_text="If set, this policy applies only to this SSR version"
    )
    effective_from = models.DateField()
    effective_to = models.DateField(null=True, blank=True)
    
    # ── Tender rates ──
    earnest_money_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0100"),
        help_text="Earnest money as fraction of estimated amount (e.g., 0.01 = 1%)"
    )
    security_deposit_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0500"),
        help_text="Security deposit as fraction of estimated amount"
    )
    
    # ── Estimate surcharge rates ──
    labour_cess_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0100"),
        help_text="Labour cess as fraction of base amount"
    )
    gst_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.1800"),
        help_text="GST as fraction of base amount"
    )
    contingency_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0300"),
        help_text="Contingency as fraction of base amount"
    )
    royalty_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0500"),
        help_text="Royalty as fraction of base amount"
    )
    
    # ── Billing deduction rates ──
    tds_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0200"),
        help_text="TDS as fraction of gross amount"
    )
    retention_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0500"),
        help_text="Retention as fraction of gross amount"
    )
    
    # ── Status ──
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "core_financial_policy"
        ordering = ["-effective_from"]
        indexes = [
            models.Index(fields=["tenant", "is_active", "effective_from"]),
        ]

    def __str__(self):
        return f"{self.name} (from {self.effective_from})"

    def calc_surcharges(self, base_amount: Decimal) -> dict:
        """Calculate all surcharges using THIS policy's rates."""
        labour_cess = base_amount * self.labour_cess_rate
        gst = base_amount * self.gst_rate
        contingency = base_amount * self.contingency_rate
        royalty = base_amount * self.royalty_rate
        other = Decimal("0")

        net = base_amount + labour_cess + gst + contingency + royalty + other

        return {
            "base_amount": base_amount,
            "labour_cess": labour_cess,
            "gst": gst,
            "contingency": contingency,
            "royalty": royalty,
            "other_charges": other,
            "net_amount": net,
            "policy_id": self.id,
            "policy_name": self.name,
        }
class AuditLog(models.Model):
    """
    Centralized audit trail for all critical business actions.
    
    Every mutation that affects financial data, approvals, or
    state transitions should create an AuditLog entry.
    
    This is the compliance backbone — never delete from this table.
    """
    ACTION_TYPES = [
        ("create", "Create"),
        ("update", "Update"),
        ("delete", "Delete"),
        ("submit", "Submit"),
        ("approve", "Approve"),
        ("reject", "Reject"),
        ("return", "Return for Revision"),
        ("lock", "Lock"),
        ("unlock", "Unlock"),
        ("revise", "Create Revision"),
        ("activate", "Activate"),
        ("archive", "Archive"),
        ("promote", "Promote"),
        ("export", "Export"),
        ("evaluate", "Evaluate"),
        ("award", "Award"),
        ("pay", "Pay"),
        ("cancel", "Cancel"),
    ]

    id = models.BigAutoField(primary_key=True)
    
    # Who
    tenant = models.ForeignKey(
        Client, on_delete=models.CASCADE, related_name="audit_logs"
    )
    user = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL, null=True,
        related_name="audit_logs",
    )
    
    # What
    content_type = models.ForeignKey(
        "contenttypes.ContentType", on_delete=models.CASCADE,
    )
    object_id = models.CharField(max_length=255)
    object_repr = models.CharField(max_length=500, blank=True)
    
    # Action
    action = models.CharField(max_length=20, choices=ACTION_TYPES)
    action_details = models.TextField(blank=True, help_text="Human-readable description")
    
    # State tracking
    before_state = models.JSONField(
        default=dict, blank=True,
        help_text="Snapshot of object state BEFORE the action",
    )
    after_state = models.JSONField(
        default=dict, blank=True,
        help_text="Snapshot of object state AFTER the action",
    )
    changes = models.JSONField(
        default=dict, blank=True,
        help_text="Diff of changed fields {field: {old, new}}",
    )
    
    # Context
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    request_path = models.CharField(max_length=500, blank=True)
    request_method = models.CharField(max_length=10, blank=True)
    
    # Metadata
    metadata = models.JSONField(
        default=dict, blank=True,
        help_text="Arbitrary context (e.g., reason, workflow step)",
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    objects = ProtectedDeleteManager()

    class Meta:
        db_table = "core_audit_log"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["tenant", "content_type", "object_id"]),
            models.Index(fields=["tenant", "action"]),
            models.Index(fields=["tenant", "user"]),
            models.Index(fields=["created_at"]),
            models.Index(fields=["tenant", "created_at"]),
        ]

    def __str__(self):
        return f"{self.action} {self.content_type.model}#{self.object_id} by {self.user}"

    class CannotDelete(Exception):
        """Raised when someone tries to delete audit log entries."""
        pass

    def delete(self, *args, **kwargs):
        raise self.CannotDelete(
            "Audit log entries cannot be deleted. "
            "This is a compliance requirement."
        )
