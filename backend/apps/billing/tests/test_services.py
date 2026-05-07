import pytest
from decimal import Decimal
from django.utils import timezone
from apps.billing.models import MeasurementBook, MBItem
from apps.tender.models import WorkOrder, Tender, TenderItem
from apps.estimator.models import ProjectEstimate
from apps.ssr.models import SSRVersion
from apps.core.models import Client
from apps.user.models import User

@pytest.mark.django_db
def test_mb_creation_flow():
    tenant = Client.objects.create(name="Test", schema_name="test")
    user = User.objects.create_user(username="u", tenant=tenant)
    ssr_v = SSRVersion.objects.create(tenant=tenant, name="SSR", version_number=1)
    estimate = ProjectEstimate.objects.create(
        tenant=tenant, ssr_version=ssr_v, title="Est", status='approved',
        location="L", department="D", funding_source="F"
    )
    tender = Tender.objects.create(
        tenant=tenant, estimate=estimate, title="T", department="D", location="L",
        estimated_amount=Decimal('1000'), earnest_money=0, security_deposit=100
    )
    from apps.estimator.models import BOQItem
    boq_item = BOQItem.objects.create(
        tenant=tenant, estimate=estimate, item_number="1", description="D",
        unit="U", rate=100, quantity=10, total_amount=1000
    )
    from apps.tender.models import Contractor, Bid
    contractor = Contractor.objects.create(
        tenant=tenant, contractor_code="C1", name="Contractor 1", type="individual"
    )
    bid = Bid.objects.create(
        tenant=tenant, tender=tender, contractor=contractor, bid_number="B1",
        bid_amount=1000, status='submitted'
    )
    ti = TenderItem.objects.create(
        tenant=tenant, tender=tender, boq_item=boq_item, item_number="1",
        description="D", unit="U", estimated_quantity=10, estimated_rate=100,
        estimated_amount=1000
    )
    wo = WorkOrder.objects.create(
        tenant=tenant, tender=tender, bid=bid, contractor=contractor,
        work_order_number="WO-1", work_order_amount=1000, security_deposit=100,
        completion_period=100
    )
    
    from apps.billing.services.billing_service import BillingService
    service = BillingService()
    
    items_data = [{
        "work_order_item_id": ti.id,
        "current_quantity": 5,
        "location": "Site A"
    }]
    
    mb = service.create_measurement_book(
        wo, timezone.now(), timezone.now(), user, items_data
    )
    
    assert mb.work_order == wo
    assert mb.total_amount == Decimal('500.00')
    assert mb.items.count() == 1
    assert mb.items.first().cumulative_quantity == Decimal('5.000')
