from django.db import transaction
from django.db.models import Sum
from apps.estimator.models import ProjectEstimate, BOQItem
from apps.ssr.models import SSRItem
from decimal import Decimal

from apps.core.retry import retry_on_deadlock
from apps.core.audit import audit

class EstimateService:

    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def update_estimate_totals(self, estimate):
        """Update estimate financial totals from BOQ items"""
        totals = BOQItem.objects.filter(
            estimate=estimate
        ).aggregate(
            total_amount=Sum('total_amount')
        )

        estimate.total_amount = totals['total_amount'] or 0

        from apps.core.financial import get_active_policy
        policy = get_active_policy(estimate.tenant_id, estimate.ssr_version_id)
        
        if policy:
            results = policy.calc_surcharges(estimate.total_amount)
            estimate.labour_cess = results["labour_cess"]
            estimate.gst = results["gst"]
            estimate.contingency = results["contingency"]
            estimate.royalty = results["royalty"]
        else:
            # Fallback to defaults if no policy found
            estimate.labour_cess = estimate.total_amount * Decimal('0.01')
            estimate.gst = estimate.total_amount * Decimal('0.18')
            estimate.contingency = estimate.total_amount * Decimal('0.03')
            estimate.royalty = estimate.total_amount * Decimal('0.05')

        estimate.net_amount = (
            estimate.total_amount +
            estimate.labour_cess +
            estimate.gst +
            estimate.contingency +
            estimate.royalty +
            estimate.other_charges
        )

        estimate.save()

    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def create_revision(self, original_estimate, user):
        """
        Create a new revision of an estimate.
        """
        # Delegate to the model method which handles everything properly
        new_estimate = original_estimate.create_revision()

        # Create revision audit
        from apps.estimator.models import RevisionAudit
        RevisionAudit.objects.create(
            tenant=original_estimate.tenant,
            from_estimate=original_estimate,
            to_estimate=new_estimate,
            ssr_version_changed=False,
            reason=f"Revision of version {original_estimate.version}",
            created_by=user,
        )

        # Update totals
        self.update_estimate_totals(new_estimate)

        # FIX: Centralized audit trail
        audit.log(
            action="revise",
            obj=new_estimate,
            user=user,
            changes={
                "version": {"old": original_estimate.version, "new": new_estimate.version},
            },
            details=f"Revision created from estimate {original_estimate.estimate_number} v{original_estimate.version}",
            metadata={
                "parent_estimate_id": original_estimate.id,
                "parent_version": original_estimate.version,
            },
        )

        return new_estimate

    def validate_ssr_compliance(self, estimate):
        """Validate that all BOQ items comply with SSR"""
        non_ssr_items = BOQItem.objects.filter(
            estimate=estimate,
            is_ssr_based=False
        )

        ssr_items = BOQItem.objects.filter(
            estimate=estimate,
            is_ssr_based=True
        )

        compliance_issues = []

        for item in non_ssr_items:
            if not item.remarks:
                compliance_issues.append(
                    f"Non-SSR item {item.item_number} missing justification"
                )

        for item in ssr_items:
            if item.ssr_item and item.rate != item.ssr_item.rate:
                deviation = ((item.rate - item.ssr_item.rate) / item.ssr_item.rate) * 100
                if abs(deviation) > 10:
                    compliance_issues.append(
                        f"SSR item {item.item_number} has {deviation:.1f}% rate deviation"
                    )

        return compliance_issues
