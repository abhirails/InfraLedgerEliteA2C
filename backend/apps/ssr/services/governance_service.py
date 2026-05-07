# backend/apps/ssr/services/governance_service.py
from django.db import transaction
from django.core.exceptions import ValidationError, PermissionDenied
from django.db.models import Sum
from apps.ssr.models import SSRVersion
from apps.estimator.models import ProjectEstimate, RevisionRequest


class SSRGovernanceService:

    @transaction.atomic
    def activate_ssr_version(self, version, user):
        """Activate SSR version with comprehensive checks.

        FIX: Uses role-based check (ADMIN/CE) instead of
        undefined Django permission 'ssr.activate_version'.
        """
        # Check if user has activation permissions via role system
        if not (user.is_superuser or user.role in ("ADMIN", "CE")):
            raise PermissionDenied(
                "Insufficient permissions to activate SSR version. "
                "Requires ADMIN or CE role."
            )

        # Check if version is ready for activation
        if version.status not in ("under_review", "draft"):
            raise ValidationError(
                "SSR version must be in draft or under review before activation"
            )

        # Validate all items have rates
        items_without_rates = version.items.filter(rate__isnull=True)
        if items_without_rates.exists():
            raise ValidationError(
                f"{items_without_rates.count()} items without rates. "
                "All items must have rates before activation."
            )

        # Perform impact analysis on existing estimates
        impact = self._analyze_activation_impact(version)

        # Activate the version
        version.activate(user)

        return impact

    def _analyze_activation_impact(self, new_version):
        """Analyze impact of activating new SSR version"""
        impact = {
            "affected_estimates": 0,
            "rate_changes": {},
            "recommendations": [],
        }

        # Get previous active version
        previous_version = (
            SSRVersion.objects.filter(
                tenant=new_version.tenant,
                schedule_type=new_version.schedule_type,
                department=new_version.department,
                region=new_version.region,
                status="active",
            )
            .exclude(pk=new_version.pk)
            .first()
        )

        if not previous_version:
            return impact

        # Compare rates between versions
        rate_comparison = self._compare_ssr_versions(previous_version, new_version)

        # Find estimates that would be affected
        estimates = ProjectEstimate.objects.filter(
            tenant=new_version.tenant,
            ssr_version=previous_version,
            status__in=["draft", "submitted", "under_review"],
        )

        impact["affected_estimates"] = estimates.count()
        impact["rate_changes"] = rate_comparison

        if estimates.exists():
            impact["recommendations"].append(
                f"Review {estimates.count()} estimates that may be affected by rate changes"
            )

        return impact

    def _compare_ssr_versions(self, old_version, new_version):
        """Compare two SSR versions for rate changes"""
        comparison = {
            "total_items": 0,
            "items_with_rate_changes": 0,
            "average_change_percentage": 0,
            "significant_changes": [],
        }

        old_items = {item.item_code: item for item in old_version.items.all()}
        new_items = {item.item_code: item for item in new_version.items.all()}

        common_codes = set(old_items.keys()) & set(new_items.keys())
        comparison["total_items"] = len(common_codes)

        total_change_percentage = 0

        for code in common_codes:
            old_item = old_items[code]
            new_item = new_items[code]

            if old_item.rate and new_item.rate:
                change_percentage = float(
                    ((new_item.rate - old_item.rate) / old_item.rate) * 100
                )
                total_change_percentage += abs(change_percentage)

                if abs(change_percentage) > 5:
                    comparison["significant_changes"].append(
                        {
                            "item_code": code,
                            "old_rate": float(old_item.rate),
                            "new_rate": float(new_item.rate),
                            "change_percentage": float(change_percentage),
                            "description": old_item.description,
                        }
                    )
                    comparison["items_with_rate_changes"] += 1

        if common_codes:
            comparison["average_change_percentage"] = total_change_percentage / len(
                common_codes
            )

        return comparison


class EstimateGovernanceService:

    def validate_estimate_for_approval(self, estimate):
        """Comprehensive validation before approval"""
        errors = []

        items_without_rates = estimate.boq_items.filter(rate__isnull=True)
        if items_without_rates.exists():
            errors.append(f"{items_without_rates.count()} BOQ items without rates")

        if estimate.ssr_version.status != "active":
            errors.append("SSR version is not active")

        financial_errors = self._validate_financial_calculations(estimate)
        errors.extend(financial_errors)

        return errors

    def _validate_financial_calculations(self, estimate):
        """Validate financial calculations"""
        errors = []

        boq_total = (
            estimate.boq_items.aggregate(Sum("total_amount"))["total_amount__sum"]
            or 0
        )
        if abs(float(boq_total) - float(estimate.total_amount)) > 0.01:
            errors.append("BOQ total doesn't match estimate total amount")

        calculated_net = estimate.total_amount
        calculated_net += estimate.labour_cess or 0
        calculated_net += estimate.gst or 0
        calculated_net += estimate.contingency or 0
        calculated_net += estimate.royalty or 0
        calculated_net += estimate.other_charges or 0

        if abs(float(calculated_net) - float(estimate.net_amount)) > 0.01:
            errors.append("Net amount calculation error")

        return errors

    def generate_audit_report(self, estimate):
        """Generate comprehensive audit report"""
        report = {
            "estimate_info": {
                "number": estimate.estimate_number,
                "version": estimate.version,
                "status": estimate.status,
                "total_amount": float(estimate.total_amount) if estimate.total_amount else 0,
                "net_amount": float(estimate.net_amount) if estimate.net_amount else 0,
            },
            "ssr_reference": {
                "version": estimate.ssr_version.version_number,
                "name": estimate.ssr_version.name,
                "effective_from": (
                    estimate.ssr_version.effective_from.isoformat()
                    if estimate.ssr_version.effective_from
                    else None
                ),
                "department": estimate.ssr_version.department,
            },
            "approval_chain": self._get_approval_chain(estimate),
            "validation_checks": self._run_validation_checks(estimate),
            "integrity_verification": (
                estimate.verify_integrity() if estimate.is_locked else None
            ),
        }
        return report

    def _get_approval_chain(self, estimate):
        chain = []
        if hasattr(estimate, "created_by") and estimate.created_by:
            chain.append(
                {
                    "action": "Created",
                    "user": estimate.created_by.username,
                    "timestamp": estimate.created_at.isoformat(),
                }
            )
        if hasattr(estimate, "reviewed_by") and estimate.reviewed_by:
            chain.append(
                {
                    "action": "Reviewed",
                    "user": estimate.reviewed_by.username,
                    "timestamp": estimate.updated_at.isoformat(),
                }
            )
        if hasattr(estimate, "approved_by") and estimate.approved_by:
            chain.append(
                {
                    "action": "Approved",
                    "user": estimate.approved_by.username,
                    "timestamp": (
                        estimate.approved_at.isoformat()
                        if estimate.approved_at
                        else None
                    ),
                }
            )
        if estimate.is_locked and estimate.locked_by:
            chain.append(
                {
                    "action": "Locked",
                    "user": estimate.locked_by.username,
                    "timestamp": (
                        estimate.locked_at.isoformat()
                        if estimate.locked_at
                        else None
                    ),
                    "authority": estimate.lock_authority,
                }
            )
        return chain

    def _run_validation_checks(self, estimate):
        checks = {
            "ssr_version_active": estimate.ssr_version.status == "active",
            "all_rates_present": not estimate.boq_items.filter(
                rate__isnull=True
            ).exists(),
            "financial_calculations_valid": len(
                self._validate_financial_calculations(estimate)
            )
            == 0,
            "ssr_references_valid": self._validate_ssr_references(estimate),
        }
        checks["all_checks_passed"] = all(checks.values())
        return checks

    def _validate_ssr_references(self, estimate):
        for item in estimate.boq_items.filter(is_ssr_based=True):
            if not item.ssr_item:
                return False
            if item.ssr_item.version != estimate.ssr_version:
                return False
        return True
