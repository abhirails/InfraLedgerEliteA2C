from django.db import transaction
from decimal import Decimal
from apps.tender.models import (
    Tender, TenderItem, Bid, BidItem, ComparativeStatement, WorkOrder
)
from apps.estimator.models import ProjectEstimate, BOQItem
from apps.core.sequences import generate_document_number

# FIX: Safe import with fallback
try:
    from apps.workflow.services.workflow_service import WorkflowService
    _HAS_WORKFLOW = True
except ImportError:
    _HAS_WORKFLOW = False
    WorkflowService = None


from apps.core.retry import retry_on_deadlock
from apps.core.audit import audit

class TenderService:
    
    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def create_tender_from_estimate(self, estimate, user, tender_data):
        """Create tender from approved estimate"""
        if estimate.status != 'approved':
            raise ValueError("Can only create tender from approved estimate")
        
        tender = Tender.objects.create(
            tenant=estimate.tenant,
            estimate=estimate,
            tender_number=generate_document_number(estimate.tenant_id, "tender"),
            title=tender_data.get('title', f"Tender for {estimate.title}"),
            department=estimate.department,
            location=getattr(estimate, 'location', ''),
            work_description=tender_data.get('work_description', ''),
            estimated_amount=estimate.net_amount,
            earnest_money=estimate.net_amount * Decimal('0.02'),
            security_deposit=estimate.net_amount * Decimal('0.05'),
            is_ssr_based=estimate.ssr_version is not None
        )
        
        tender_items = []
        for boq_item in estimate.boq_items.all():
            tender_items.append(TenderItem(
                tenant=estimate.tenant,
                tender=tender,
                boq_item=boq_item,
                item_number=boq_item.item_number,
                description=boq_item.description,
                unit=boq_item.unit,
                estimated_quantity=boq_item.quantity,
                estimated_rate=boq_item.rate,
                estimated_amount=boq_item.total_amount,
                ssr_item=boq_item.ssr_item,
                ssr_rate=boq_item.ssr_item.rate if boq_item.ssr_item else None
            ))
        
        TenderItem.objects.bulk_create(tender_items)
        
        # FIX: Audit trail
        audit.log(
            action="create",
            obj=tender,
            user=user,
            details=f"Tender created from estimate {estimate.estimate_number}",
            metadata={
                "estimate_id": estimate.id,
                "estimate_number": estimate.estimate_number,
            },
        )
        
        # FIX: Only initiate workflow if available
        if _HAS_WORKFLOW and WorkflowService is not None:
            try:
                workflow_service = WorkflowService()
                workflow_service.initiate_approval(tender, 'tender', user, "Tender created from estimate")
            except Exception as e:
                # Log but don't fail tender creation if workflow fails
                import logging
                logging.getLogger(__name__).warning(
                    "Workflow initiation failed for tender %s: %s",
                    tender.tender_number, str(e)
                )
        
        return tender
    
    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def evaluate_bids(self, tender):
        """Evaluate all bids for a tender"""
        bids = Bid.objects.filter(tender=tender, status__in=['submitted', 'under_evaluation'])
        comparative_data = []
        for bid in bids:
            if not self._is_contractor_qualified(bid.contractor, tender):
                bid.status = 'disqualified'
                bid.disqualified_reason = "Contractor not qualified"
                bid.save()
                continue
            
            technical_score = Decimal('80.0')
            financial_score = self._evaluate_financial_proposal(bid)
            total_score = (technical_score * Decimal('0.4') + financial_score * Decimal('0.6'))
            
            bid.evaluation_score = total_score
            bid.status = 'under_evaluation'
            bid.save()
            comparative_data.append({'bid': bid, 'score': total_score, 'amount': bid.bid_amount})
        
        comparative_data.sort(
            key=lambda x: (-x['score'], x['amount'])
        )
        for rank, data in enumerate(comparative_data, 1):
            data['bid'].ranking = rank
            data['bid'].save()

        # FIX: Audit trail for evaluation
        audit.log(
            action="evaluate",
            obj=tender,
            user=None, # System action
            details=f"Evaluated {len(comparative_data)} bids",
        )
        return comparative_data
    
    def _is_contractor_qualified(self, contractor, tender):
        if contractor.is_blacklisted: return False
        if contractor.financial_limit and tender.estimated_amount > contractor.financial_limit: return False
        return True
    
    def _evaluate_financial_proposal(self, bid):
        tender = bid.tender
        if bid.bid_amount > tender.estimated_amount * Decimal('1.2'): return Decimal('60.0')
        elif bid.bid_amount < tender.estimated_amount * Decimal('0.8'): return Decimal('70.0')
        else: return Decimal('90.0')
    
    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def generate_comparative_statement(self, tender, user):
        evaluated_bids = Bid.objects.filter(tender=tender, status='under_evaluation').order_by('ranking')[:3]
        if not evaluated_bids: raise ValueError("No evaluated bids found")
        l1_bid = evaluated_bids[0]

        # Use centralized savings logic
        from apps.core.financial import calculate_savings
        savings = calculate_savings(tender.estimated_amount, l1_bid.bid_amount)

        statement = ComparativeStatement.objects.create(
            tenant=tender.tenant,
            tender=tender,
            statement_number=f"CS-{tender.tender_number}",
            prepared_by=user,
            l1_bid=l1_bid,
            l2_bid=evaluated_bids[1] if len(evaluated_bids) > 1 else None,
            l3_bid=evaluated_bids[2] if len(evaluated_bids) > 2 else None,
            amount_saving=savings["amount"],
            percentage_saving=savings["percentage"],
            recommended_bid=l1_bid
        )

        # FIX: Audit trail
        audit.log(
            action="evaluate",
            obj=statement,
            user=user,
            details=f"Comparative statement generated for tender {tender.tender_number}",
        )
        return statement
    
    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def issue_work_order(self, comparative_statement, user):
        tender = comparative_statement.tender
        recommended_bid = comparative_statement.recommended_bid
        
        work_order = WorkOrder.objects.create(
            tenant=tender.tenant,
            tender=tender,
            bid=recommended_bid,
            contractor=recommended_bid.contractor,
            work_order_number=generate_document_number(tender.tenant_id, "work_order"),
            work_order_amount=recommended_bid.bid_amount,
            security_deposit=tender.security_deposit,
            completion_period=180,
            status='issued'
        )
        
        old_bid_status = recommended_bid.status
        old_tender_status = tender.status
        
        recommended_bid.status = 'awarded'
        recommended_bid.save()
        tender.status = 'awarded'
        tender.save()

        # FIX: Audit trail
        audit.log(
            action="award",
            obj=work_order,
            user=user,
            changes={
                "tender_status": {"old": old_tender_status, "new": "awarded"},
                "bid_status": {"old": old_bid_status, "new": "awarded"},
            },
            details=f"Work order issued to {recommended_bid.contractor.name}",
            metadata={
                "tender_id": tender.id,
                "bid_id": recommended_bid.id,
                "contractor_id": recommended_bid.contractor_id,
                "amount": str(recommended_bid.bid_amount),
            },
        )

        # FIX: Safe workflow initiation
        if _HAS_WORKFLOW and WorkflowService is not None:
            try:
                workflow_service = WorkflowService()
                workflow_service.initiate_approval(work_order, 'work_order', user, "Work order issued")
            except Exception as e:
                import logging
                logging.getLogger(__name__).warning(
                    "Workflow initiation failed for work order %s: %s",
                    work_order.work_order_number, str(e)
                )

        return work_order
