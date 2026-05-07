from django.core.exceptions import PermissionDenied
from django.conf import settings

class SSRSecurityManager:
    """
    FIX: Replaced undefined Django permission checks (ssr.upload_ssr, etc.)
    with role-based checks that align with the User.role field.
    """

    # Role-based permission mapping
    ROLE_PERMISSIONS = {
        'ADMIN': ['upload_ssr', 'activate_ssr', 'deactivate_ssr', 'manage_versions',
                   'create_estimate', 'edit_estimate', 'submit_estimate',
                   'review_estimate', 'approve_estimate', 'lock_estimate',
                   'view_audit_trails', 'export_reports', 'verify_integrity',
                   'view_estimates', 'view_ssr', 'lock_cross_department',
                   'authority_level_1', 'authority_level_2', 'authority_level_3',
                   'authority_level_4', 'view_cross_department'],
        'CE': ['upload_ssr', 'activate_ssr', 'deactivate_ssr', 'manage_versions',
               'create_estimate', 'edit_estimate', 'submit_estimate',
               'review_estimate', 'approve_estimate', 'lock_estimate',
               'view_audit_trails', 'export_reports', 'verify_integrity',
               'view_estimates', 'view_ssr', 'lock_cross_department',
               'authority_level_1', 'authority_level_2', 'authority_level_3',
               'authority_level_4', 'view_cross_department'],
        'SE': ['upload_ssr', 'create_estimate', 'edit_estimate', 'submit_estimate',
               'review_estimate', 'approve_estimate', 'lock_estimate',
               'view_audit_trails', 'export_reports', 'verify_integrity',
               'view_estimates', 'view_ssr',
               'authority_level_1', 'authority_level_2', 'authority_level_3',
               'view_cross_department'],
        'EE': ['create_estimate', 'edit_estimate', 'submit_estimate',
               'review_estimate', 'view_audit_trails', 'view_estimates', 'view_ssr',
               'authority_level_1', 'authority_level_2'],
        'AE': ['create_estimate', 'edit_estimate', 'submit_estimate',
               'view_estimates', 'view_ssr', 'authority_level_1'],
        'JE': ['view_estimates', 'view_ssr'],
        'CONTRACTOR': ['view_estimates', 'view_ssr'],
        'VIEWER': ['view_estimates', 'view_ssr'],
    }

    def _has_permission(self, user, permission: str) -> bool:
        """Check if user has a permission via their role."""
        if user.is_superuser:
            return True
        role = getattr(user, 'role', '')
        allowed = self.ROLE_PERMISSIONS.get(role, [])
        return permission in allowed

    def check_ssr_upload_permission(self, user):
        """Check if user can upload SSR"""
        if not self._has_permission(user, 'upload_ssr'):
            raise PermissionDenied(
                "Insufficient permissions to upload SSR. "
                "Requires ADMIN or CE role."
            )

        if not user.is_active:
            raise PermissionDenied("User account is not active")

        return True

    def check_estimate_lock_permission(self, user, estimate):
        """Check if user can lock estimate"""
        if not self._has_permission(user, 'lock_estimate'):
            raise PermissionDenied(
                "Insufficient permissions to lock estimates. "
                "Requires ADMIN, CE, or SE role."
            )

        # Department-specific permissions
        if (user.department and estimate.ssr_version.department and
            user.department != estimate.ssr_version.department and
            not self._has_permission(user, 'lock_cross_department')):
            raise PermissionDenied("Cannot lock estimates from other departments")

        # Authority level check
        required_authority = self._get_required_authority(estimate.net_amount)
        if not self._has_permission(user, f'authority_{required_authority}'):
            raise PermissionDenied(f"Requires authority level {required_authority}")

        return True

    def _get_required_authority(self, amount):
        """Determine required authority level based on amount"""
        if not amount:
            return 'level_1'

        amount = float(amount)
        if amount <= 1000000:
            return 'level_1'
        elif amount <= 5000000:
            return 'level_2'
        elif amount <= 20000000:
            return 'level_3'
        else:
            return 'level_4'

    def validate_ssr_access(self, user, ssr_version):
        """Validate user access to SSR version"""
        # Tenant isolation
        if user.tenant != ssr_version.tenant:
            raise PermissionDenied("Access to SSR version denied")

        # Department restrictions
        if (user.department and ssr_version.department and
            user.department != ssr_version.department and
            not self._has_permission(user, 'view_cross_department')):
            raise PermissionDenied("Cannot access SSR versions from other departments")

        return True

class DataIntegrityValidator:

    def validate_estimate_integrity(self, estimate):
        """Comprehensive estimate integrity validation"""
        violations = []

        # Check SSR snapshot integrity
        if estimate.is_locked:
            integrity_ok, message = estimate.verify_integrity()
            if not integrity_ok:
                violations.append(f"SSR snapshot integrity failed: {message}")

        # Check rate consistency
        rate_violations = self._validate_rate_consistency(estimate)
        violations.extend(rate_violations)

        # Check BOQ calculations
        calculation_violations = self._validate_calculations(estimate)
        violations.extend(calculation_violations)

        # Check audit trail
        audit_violations = self._validate_audit_trail(estimate)
        violations.extend(audit_violations)

        return violations

    def _validate_rate_consistency(self, estimate):
        """Validate rate consistency across the estimate"""
        violations = []

        for boq_item in estimate.boq_items.filter(is_ssr_based=True):
            if boq_item.ssr_item and boq_item.rate:
                ssr_rate = float(boq_item.ssr_item.rate) if boq_item.ssr_item.rate else 0
                boq_rate = float(boq_item.rate)

                # Allow minor deviations for approved items
                if abs(ssr_rate - boq_rate) > 0.01 and not estimate.is_locked:
                    violations.append(
                        f"Rate deviation for item {boq_item.item_number}: "
                        f"SSR rate {ssr_rate} vs BOQ rate {boq_rate}"
                    )

        return violations

    def _validate_calculations(self, estimate):
        """Validate mathematical calculations"""
        violations = []

        # BOQ total validation
        calculated_total = sum(
            float(item.total_amount) for item in estimate.boq_items.all()
            if item.total_amount is not None
        )

        if abs(calculated_total - float(estimate.total_amount)) > 0.01:
            violations.append(
                f"BOQ total mismatch: calculated {calculated_total} vs stored {estimate.total_amount}"
            )

        # Net amount validation
        calculated_net = float(estimate.total_amount)
        calculated_net += float(estimate.labour_cess) if estimate.labour_cess else 0
        calculated_net += float(estimate.gst) if estimate.gst else 0
        calculated_net += float(estimate.contingency) if estimate.contingency else 0
        calculated_net += float(estimate.royalty) if estimate.royalty else 0
        calculated_net += float(estimate.other_charges) if estimate.other_charges else 0

        if abs(calculated_net - float(estimate.net_amount)) > 0.01:
            violations.append(
                f"Net amount mismatch: calculated {calculated_net} vs stored {estimate.net_amount}"
            )

        return violations

    def _validate_audit_trail(self, estimate):
        """Validate audit trail completeness"""
        violations = []

        # Check required approvals
        if estimate.status == 'approved' and not estimate.approved_by:
            violations.append("Missing approval information")

        if estimate.is_locked and not estimate.locked_by:
            violations.append("Missing lock information")

        # Check timestamp consistency
        if estimate.approved_at and estimate.locked_at:
            if estimate.locked_at < estimate.approved_at:
                violations.append("Lock timestamp before approval timestamp")

        return violations
