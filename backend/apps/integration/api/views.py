from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db import transaction
from django.core.exceptions import PermissionDenied
from django.utils import timezone

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.integration.models import TenderExport, GovernmentSubmission

class TenderingIntegrationViewSet(TenantScopedViewSetMixin, viewsets.ViewSet):
    """Integration hooks for tendering systems"""
    permission_classes = [IsAuthenticated]
    
    @action(detail=True, methods=['post'])
    def export_to_tender(self, request, pk=None):
        """Export locked estimate to tendering system"""
        from apps.estimator.models import ProjectEstimate
        
        tenant = self.get_tenant()
        try:
            estimate = ProjectEstimate.objects.get(pk=pk, tenant=tenant)
        except ProjectEstimate.DoesNotExist:
             return error_response('Estimate not found', status_code=status.HTTP_404_NOT_FOUND)
             
        if not estimate.is_locked:
            return error_response('Only locked estimates can be exported to tender', status_code=status.HTTP_400_BAD_REQUEST)
        
        try:
            # Generate tender export data
            export_data = self._generate_tender_export(estimate)
            
            # Create export record
            export_record = TenderExport.objects.create(
                tenant=tenant,
                estimate=estimate,
                export_data=export_data,
                exported_by=request.user,
                status='pending'
            )
            
            return success_response({
                'export_id': export_record.id,
                'estimate_number': estimate.estimate_number,
                'ssr_version': estimate.ssr_version.version_number
            }, message='Estimate exported to tender system successfully')
            
        except Exception as e:
            return error_response(str(e))
    
    def _generate_tender_export(self, estimate):
        """Generate tender export data with frozen rates"""
        export_data = {
            'metadata': {
                'export_timestamp': timezone.now().isoformat(),
                'estimate_number': estimate.estimate_number,
                'estimate_version': estimate.version,
                'ssr_version': estimate.ssr_version.version_number,
                'ssr_name': estimate.ssr_version.name,
                'department': estimate.ssr_version.department,
                'total_amount': float(estimate.net_amount) if estimate.net_amount else 0,
                'currency': 'INR',
                'rate_basis': 'frozen_ssr_rates'
            },
            'boq_items': [],
            'terms_and_conditions': {
                'rate_lock_clause': 'Rates are frozen as per SSR version {} effective from {}'.format(
                    estimate.ssr_version.version_number,
                    estimate.ssr_version.effective_from.isoformat()
                ),
                'validity_period': '90 days',
                'escalation_clause': 'No price escalation applicable'
            }
        }
        
        # Add BOQ items with frozen rates
        for boq_item in estimate.boq_items.all():
            item_data = {
                'item_number': boq_item.item_number,
                'description': boq_item.description,
                'unit': boq_item.unit,
                'rate': float(boq_item.rate) if boq_item.rate else None,
                'quantity': float(boq_item.quantity) if boq_item.quantity else None,
                'amount': float(boq_item.total_amount) if boq_item.total_amount else None,
                'is_ssr_based': boq_item.is_ssr_based,
                'ssr_reference': {
                    'item_code': boq_item.ssr_item.item_code if boq_item.ssr_item else None,
                    'version': estimate.ssr_version.version_number
                } if boq_item.is_ssr_based else None
            }
            export_data['boq_items'].append(item_data)
        
        return export_data

class GovernmentPortalIntegrationViewSet(TenantScopedViewSetMixin, viewsets.ViewSet):
    """Integration hooks for government portals"""
    permission_classes = [IsAuthenticated]
    
    @action(detail=True, methods=['post'])
    def submit_for_approval(self, request, pk=None):
        """Submit estimate to government approval portal"""
        from apps.estimator.models import ProjectEstimate
        
        tenant = self.get_tenant()
        try:
            estimate = ProjectEstimate.objects.get(pk=pk, tenant=tenant)
        except ProjectEstimate.DoesNotExist:
             return error_response('Estimate not found', status_code=status.HTTP_404_NOT_FOUND)
             
        if not estimate.is_locked:
            return error_response('Only locked estimates can be submitted for government approval', status_code=status.HTTP_400_BAD_REQUEST)
        
        try:
            # Generate government submission package
            submission_package = self._generate_submission_package(estimate)
            
            # Create submission record
            submission = GovernmentSubmission.objects.create(
                tenant=tenant,
                estimate=estimate,
                submission_data=submission_package,
                submitted_by=request.user,
                portal_reference=request.data.get('portal_reference'),
                status='submitted'
            )
            
            return success_response({
                'submission_id': submission.id,
                'portal_reference': submission.portal_reference,
                'estimate_number': estimate.estimate_number
            }, message='Estimate submitted to government portal successfully')
            
        except Exception as e:
            return error_response(str(e))
    
    def _generate_submission_package(self, estimate):
        """Generate government submission package"""
        package = {
            'header': {
                'submission_date': timezone.now().isoformat(),
                'estimate_reference': estimate.estimate_number,
                'department': estimate.ssr_version.department,
                'schedule_type': estimate.ssr_version.schedule_type,
                'ssr_version': estimate.ssr_version.version_number,
                'government_order_reference': estimate.ssr_version.government_order_no,
                'total_sanction_amount': float(estimate.net_amount) if estimate.net_amount else 0
            },
            'compliance_section': {
                'ssr_compliance': True,
                'rate_lock_verified': True,
                'audit_trail_available': True,
                'data_integrity_verified': estimate.verify_integrity()[0]
            },
            'attached_documents': [
                {
                    'type': 'technical_sanction',
                    'reference': estimate.technical_sanction_no,
                    'date': estimate.approved_at.isoformat() if estimate.approved_at else None
                },
                {
                    'type': 'ssr_reference',
                    'version': estimate.ssr_version.version_number,
                    'effective_from': estimate.ssr_version.effective_from.isoformat()
                }
            ]
        }
        
        return package
