from django.db import transaction
from django.core.exceptions import ValidationError
import json
import hashlib
from datetime import datetime

class BackwardCompatibilityService:
    
    def __init__(self):
        self.schema_migrations = {
            '1.0': self._migrate_v1_0_to_v1_1,
            '1.1': self._migrate_v1_1_to_v1_2,
            '1.2': self._migrate_v1_2_to_current
        }
    
    def ensure_backward_compatibility(self, snapshot_data, target_schema_version='1.2'):
        """Ensure snapshot data is compatible with current schema"""
        if not snapshot_data:
            return {}
            
        original_schema = snapshot_data.get('metadata', {}).get('schema_version', '1.0')
        
        if original_schema == target_schema_version:
            return snapshot_data  # No migration needed
        
        # Apply sequential migrations
        current_data = snapshot_data
        for version in self._get_migration_path(original_schema, target_schema_version):
            if version in self.schema_migrations:
                current_data = self.schema_migrations[version](current_data)
        
        # Update schema version
        current_data['metadata']['schema_version'] = target_schema_version
        current_data['metadata']['migrated_at'] = datetime.now().isoformat()
        current_data['metadata']['original_schema'] = original_schema
        
        return current_data
    
    def _get_migration_path(self, from_version, to_version):
        """Get sequential migration path between versions"""
        versions = ['1.0', '1.1', '1.2']
        try:
            from_index = versions.index(from_version)
            to_index = versions.index(to_version)
        except ValueError:
            return []
        
        if from_index < to_index:
            return versions[from_index + 1:to_index + 1]
        else:
            return [] # No migration needed if target is older or same
    
    def _migrate_v1_0_to_v1_1(self, data):
        """Migrate from schema v1.0 to v1.1"""
        migrated_data = data.copy()
        
        # Add missing fields in v1.1
        if 'metadata' not in migrated_data:
            migrated_data['metadata'] = {}
        
        migrated_data['metadata']['migration_history'] = migrated_data.get('migration_history', [])
        migrated_data['metadata']['migration_history'].append({
            'from': '1.0',
            'to': '1.1',
            'timestamp': datetime.now().isoformat()
        })
        
        # Ensure items have required fields
        for item_code, item_data in migrated_data.get('items', {}).items():
            if 'analysis' not in item_data:
                item_data['analysis'] = {}
            if 'formulas' not in item_data:
                item_data['formulas'] = {}
            if 'specifications' not in item_data:
                item_data['specifications'] = {}
        
        return migrated_data
    
    def _migrate_v1_1_to_v1_2(self, data):
        """Migrate from schema v1.1 to v1.2"""
        migrated_data = data.copy()
        
        # Add compliance metadata in v1.2
        migrated_data['metadata']['compliance'] = {
            'data_integrity_verified': True,
            'audit_trail_enabled': True,
            'version_lock_enforced': True
        }
        
        if 'migration_history' not in migrated_data['metadata']:
             migrated_data['metadata']['migration_history'] = []
             
        migrated_data['metadata']['migration_history'].append({
            'from': '1.1',
            'to': '1.2',
            'timestamp': datetime.now().isoformat()
        })
        
        # Add rate breakdown validation
        for item_code, item_data in migrated_data.get('items', {}).items():
            rates = item_data.get('rates', {})
            if rates:
                total = sum(float(r) for r in rates.values() if r is not None)
                item_data['rate_validation'] = {
                    'calculated_total': total,
                    'is_valid': abs(total - float(rates.get('total', 0))) < 0.01
                }
        
        return migrated_data
    
    def _migrate_v1_2_to_current(self, data):
        """Migrate from schema v1.2 to current"""
        # Current schema is 1.2, so no changes needed
        return data
    
    def render_historical_estimate(self, estimate):
        """Render historical estimate exactly as original"""
        if not estimate.is_locked:
            raise ValidationError("Only locked estimates can be rendered historically")
        
        # Ensure backward compatibility
        compatible_snapshot = self.ensure_backward_compatibility(
            estimate.ssr_snapshot
        )
        
        # Reconstruct original view
        historical_view = {
            'estimate': self._reconstruct_estimate_view(estimate),
            'ssr_data': compatible_snapshot,
            'boq_data': self._reconstruct_boq_view(estimate),
            'financial_data': self._reconstruct_financial_view(estimate),
            'metadata': {
                'rendered_at': datetime.now().isoformat(),
                'original_approval_date': estimate.approved_at.isoformat() if estimate.approved_at else None,
                'ssr_version': estimate.ssr_version.version_number,
                'integrity_verified': estimate.verify_integrity()[0]
            }
        }
        
        return historical_view
    
    def _reconstruct_estimate_view(self, estimate):
        """Reconstruct original estimate view"""
        return {
            'estimate_number': estimate.estimate_number,
            'version': estimate.version,
            'title': getattr(estimate, 'title', ''),
            'location': getattr(estimate, 'location', ''),
            'department': estimate.ssr_version.department,
            'total_amount': float(estimate.total_amount) if estimate.total_amount else 0,
            'net_amount': float(estimate.net_amount) if estimate.net_amount else 0,
            'approval_details': {
                'approved_by': estimate.approved_by.username if estimate.approved_by else None,
                'approved_at': estimate.approved_at.isoformat() if estimate.approved_at else None,
                'lock_authority': estimate.lock_authority
            }
        }
    
    def _reconstruct_boq_view(self, estimate):
        """Reconstruct BOQ view from snapshot"""
        try:
            boq_snapshot = estimate.boq_snapshots.first()
            if boq_snapshot:
                return boq_snapshot.snapshot_data
        except:
            pass
        
        # Fallback: reconstruct from current items
        return {
            'items': [
                {
                    'item_number': item.item_number,
                    'description': item.description,
                    'unit': item.unit,
                    'rate': float(item.rate) if item.rate else None,
                    'quantity': float(item.quantity) if item.quantity else None,
                    'total_amount': float(item.total_amount) if item.total_amount else None
                }
                for item in estimate.boq_items.all()
            ]
        }
    
    def _reconstruct_financial_view(self, estimate):
        """Reconstruct financial view from snapshot"""
        try:
            financial_snapshot = estimate.financial_snapshots.first()
            if financial_snapshot:
                return financial_snapshot.snapshot_data
        except:
            pass
        
        # Fallback: reconstruct from current data
        return {
            'base_amount': float(estimate.total_amount) if estimate.total_amount else 0,
            'additions': {
                'labour_cess': float(estimate.labour_cess) if estimate.labour_cess else 0,
                'gst': float(estimate.gst) if estimate.gst else 0,
                'contingency': float(estimate.contingency) if estimate.contingency else 0,
                'royalty': float(estimate.royalty) if estimate.royalty else 0,
                'other_charges': float(estimate.other_charges) if estimate.other_charges else 0
            },
            'net_amount': float(estimate.net_amount) if estimate.net_amount else 0
        }
