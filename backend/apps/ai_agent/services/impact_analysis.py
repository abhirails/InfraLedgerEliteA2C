from django.db import transaction
from django.core.exceptions import ValidationError
from apps.ssr.models import SSRVersion
from apps.estimator.models import ProjectEstimate
import numpy as np
from datetime import datetime

class ImpactAnalysisService:
    
    def analyze_ssr_impact(self, old_version, new_version):
        """Comprehensive impact analysis between SSR versions"""
        analysis = {
            'summary': {
                'total_items_compared': 0,
                'items_with_changes': 0,
                'average_rate_change': 0,
                'max_increase': 0,
                'max_decrease': 0,
                'overall_impact': 'neutral'
            },
            'detailed_analysis': [],
            'recommendations': [],
            'risk_assessment': {}
        }
        
        # Get common items
        old_items = {item.item_code: item for item in old_version.items.all()}
        new_items = {item.item_code: item for item in new_version.items.all()}
        common_codes = set(old_items.keys()) & set(new_items.keys())
        
        analysis['summary']['total_items_compared'] = len(common_codes)
        
        changes = []
        rate_changes = []
        
        for code in common_codes:
            old_item = old_items[code]
            new_item = new_items[code]
            
            if old_item.rate and new_item.rate:
                change_percentage = ((new_item.rate - old_item.rate) / old_item.rate) * 100
                rate_changes.append(change_percentage)
                
                if abs(change_percentage) > 1:  # Significant change threshold
                    changes.append({
                        'item_code': code,
                        'description': old_item.description,
                        'unit': old_item.unit,
                        'old_rate': float(old_item.rate),
                        'new_rate': float(new_item.rate),
                        'change_amount': float(new_item.rate - old_item.rate),
                        'change_percentage': float(change_percentage),
                        'impact': 'increase' if change_percentage > 0 else 'decrease',
                        'category': old_item.category
                    })
                    analysis['summary']['items_with_changes'] += 1
        
        # Calculate summary statistics
        if rate_changes:
            analysis['summary']['average_rate_change'] = float(np.mean(rate_changes))
            analysis['summary']['max_increase'] = float(np.max(rate_changes))
            analysis['summary']['max_decrease'] = float(np.min(rate_changes))
            
            # Determine overall impact
            avg_change = analysis['summary']['average_rate_change']
            if avg_change > 5:
                analysis['summary']['overall_impact'] = 'significant_increase'
            elif avg_change > 2:
                analysis['summary']['overall_impact'] = 'moderate_increase'
            elif avg_change < -5:
                analysis['summary']['overall_impact'] = 'significant_decrease'
            elif avg_change < -2:
                analysis['summary']['overall_impact'] = 'moderate_decrease'
        
        analysis['detailed_analysis'] = changes
        
        # Generate recommendations
        self._generate_recommendations(analysis)
        
        # Risk assessment
        self._assess_risks(analysis)
        
        return analysis
    
    def _generate_recommendations(self, analysis):
        """Generate AI-powered recommendations"""
        overall_impact = analysis['summary']['overall_impact']
        items_with_changes = analysis['summary']['items_with_changes']
        
        if overall_impact == 'significant_increase':
            analysis['recommendations'].append(
                "Consider value engineering to mitigate significant cost increases"
            )
            analysis['recommendations'].append(
                "Review alternative materials or methods for high-increase items"
            )
        
        elif overall_impact == 'significant_decrease':
            analysis['recommendations'].append(
                "Verify rate decreases are realistic and sustainable"
            )
            analysis['recommendations'].append(
                "Check for potential quality compromises in reduced rates"
            )
        
        if items_with_changes > 0:
            analysis['recommendations'].append(
                f"Review {items_with_changes} items with rate changes above 1%"
            )
        
        # Add specific recommendations for top changes
        significant_changes = [c for c in analysis['detailed_analysis'] if abs(c['change_percentage']) > 10]
        if significant_changes:
            top_increase = max(significant_changes, key=lambda x: x['change_percentage'])
            top_decrease = min(significant_changes, key=lambda x: x['change_percentage'])
            
            analysis['recommendations'].append(
                f"Highest increase: {top_increase['item_code']} ({top_increase['change_percentage']:.1f}%) - {top_increase['description']}"
            )
            analysis['recommendations'].append(
                f"Highest decrease: {top_decrease['item_code']} ({top_decrease['change_percentage']:.1f}%) - {top_decrease['description']}"
            )
    
    def _assess_risks(self, analysis):
        """Assess risks associated with rate changes"""
        risks = []
        
        # High increase risk
        high_increases = [c for c in analysis['detailed_analysis'] if c['change_percentage'] > 20]
        if high_increases:
            risks.append({
                'type': 'cost_escalation',
                'severity': 'high',
                'description': f"{len(high_increases)} items with >20% rate increase",
                'impact': 'budget_overrun'
            })
        
        # High decrease risk (quality concerns)
        high_decreases = [c for c in analysis['detailed_analysis'] if c['change_percentage'] < -20]
        if high_decreases:
            risks.append({
                'type': 'quality_risk',
                'severity': 'medium',
                'description': f"{len(high_decreases)} items with >20% rate decrease",
                'impact': 'potential_quality_reduction'
            })
        
        # Many changes risk
        if analysis['summary']['items_with_changes'] > 100:
            risks.append({
                'type': 'implementation_risk',
                'severity': 'medium',
                'description': "Large number of rate changes may require extensive re-estimation",
                'impact': 'project_delay'
            })
        
        analysis['risk_assessment'] = {
            'total_risks': len(risks),
            'high_risks': len([r for r in risks if r['severity'] == 'high']),
            'medium_risks': len([r for r in risks if r['severity'] == 'medium']),
            'low_risks': len([r for r in risks if r['severity'] == 'low']),
            'detailed_risks': risks
        }
    
    def estimate_revision_impact(self, estimate, new_ssr_version):
        """Analyze impact of revising estimate with new SSR version"""
        if not estimate.is_locked:
            raise ValidationError("Impact analysis only applicable for locked estimates")
        
        # Get current SSR version impact
        ssr_impact = self.analyze_ssr_impact(estimate.ssr_version, new_ssr_version)
        
        # Estimate-specific impact
        estimate_impact = {
            'current_estimate_value': float(estimate.net_amount) if estimate.net_amount else 0,
            'projected_estimate_value': 0,
            'projected_change': 0,
            'affected_boq_items': 0,
            'item_level_impact': []
        }
        
        # Calculate projected impact
        boq_impact = self._calculate_boq_impact(estimate, new_ssr_version)
        estimate_impact.update(boq_impact)
        
        # Combine analyses
        comprehensive_impact = {
            'ssr_level_analysis': ssr_impact,
            'estimate_level_analysis': estimate_impact,
            'recommendations': self._generate_revision_recommendations(ssr_impact, estimate_impact)
        }
        
        return comprehensive_impact
    
    def _calculate_boq_impact(self, estimate, new_ssr_version):
        """Calculate BOQ-level impact"""
        impact = {
            'projected_estimate_value': 0,
            'projected_change': 0,
            'affected_boq_items': 0,
            'item_level_impact': []
        }
        
        current_total = float(estimate.net_amount) if estimate.net_amount else 0
        projected_total = 0
        affected_items = 0
        
        new_items_dict = {item.item_code: item for item in new_ssr_version.items.all()}
        
        for boq_item in estimate.boq_items.filter(is_ssr_based=True):
            if boq_item.ssr_item and boq_item.ssr_item.item_code in new_items_dict:
                new_ssr_item = new_items_dict[boq_item.ssr_item.item_code]
                
                if new_ssr_item.rate and boq_item.rate:
                    old_rate = float(boq_item.rate)
                    new_rate = float(new_ssr_item.rate)
                    
                    if abs(new_rate - old_rate) > 0.01:
                        affected_items += 1
                        item_impact = {
                            'item_number': boq_item.item_number,
                            'description': boq_item.description,
                            'quantity': float(boq_item.quantity) if boq_item.quantity else 0,
                            'old_rate': old_rate,
                            'new_rate': new_rate,
                            'rate_change': new_rate - old_rate,
                            'rate_change_percentage': ((new_rate - old_rate) / old_rate) * 100,
                            'old_amount': float(boq_item.total_amount) if boq_item.total_amount else 0,
                            'new_amount': float(boq_item.quantity) * new_rate if boq_item.quantity else 0,
                            'amount_change': (float(boq_item.quantity) * new_rate) - float(boq_item.total_amount) if boq_item.quantity and boq_item.total_amount else 0
                        }
                        impact['item_level_impact'].append(item_impact)
                        
                        # Add to projected total
                        projected_total += item_impact['new_amount']
                    else:
                        # No rate change, use original amount
                        projected_total += float(boq_item.total_amount) if boq_item.total_amount else 0
                else:
                    # Use original amount if rates not available
                    projected_total += float(boq_item.total_amount) if boq_item.total_amount else 0
            else:
                # Non-SSR based or item not found, use original amount
                projected_total += float(boq_item.total_amount) if boq_item.total_amount else 0
        
        # Add non-item costs (taxes, contingencies, etc.)
        # This is simplified - should use the same percentage calculations
        non_item_costs = current_total - sum(float(item.total_amount) for item in estimate.boq_items.all() if item.total_amount)
        projected_total += non_item_costs
        
        impact['projected_estimate_value'] = projected_total
        impact['projected_change'] = projected_total - current_total
        impact['projected_change_percentage'] = ((projected_total - current_total) / current_total) * 100 if current_total else 0
        impact['affected_boq_items'] = affected_items
        
        return impact
    
    def _generate_revision_recommendations(self, ssr_impact, estimate_impact):
        """Generate revision recommendations"""
        recommendations = []
        
        overall_impact = ssr_impact['summary']['overall_impact']
        projected_change = estimate_impact['projected_change_percentage']
        
        if abs(projected_change) > 10:
            recommendations.append(
                f"Significant projected {'increase' if projected_change > 0 else 'decrease'} of {abs(projected_change):.1f}% in estimate value"
            )
            
            if projected_change > 10:
                recommendations.append("Consider value engineering before proceeding with revision")
            elif projected_change < -10:
                recommendations.append("Verify rate decreases are realistic and won't compromise quality")
        
        if estimate_impact['affected_boq_items'] > 0:
            recommendations.append(
                f"{estimate_impact['affected_boq_items']} BOQ items will be affected by rate changes"
            )
        
        # Add SSR-level recommendations
        recommendations.extend(ssr_impact['recommendations'])
        
        return recommendations
