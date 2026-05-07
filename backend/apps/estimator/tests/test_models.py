import pytest
from apps.estimator.models import ProjectEstimate, BOQItem
from apps.ssr.models import SSRVersion, SSRItem
from apps.core.models import Client

@pytest.mark.django_db
def test_project_estimate_creation():
    tenant = Client.objects.create(name="Test", schema_name="test")
    ssr_v = SSRVersion.objects.create(tenant=tenant, name="SSR 2024", version_number=1)
    
    estimate = ProjectEstimate.objects.create(
        tenant=tenant,
        ssr_version=ssr_v,
        title="Test Bridge",
        location="City A",
        department="PWD",
        estimate_type="Original"
    )
    
    assert estimate.estimate_number.startswith("EST-PWD-")
    assert estimate.status == 'draft'

@pytest.mark.django_db
def test_boq_item_calculation():
    tenant = Client.objects.create(name="Test", schema_name="test")
    ssr_v = SSRVersion.objects.create(tenant=tenant, name="SSR 2024", version_number=1)
    estimate = ProjectEstimate.objects.create(tenant=tenant, ssr_version=ssr_v, title="T")
    
    item = BOQItem.objects.create(
        tenant=tenant,
        estimate=estimate,
        item_number="1.1",
        description="Excavation",
        unit="cum",
        rate=100.0,
        quantity=50.0
    )
    
    assert item.total_amount == 5000.0
