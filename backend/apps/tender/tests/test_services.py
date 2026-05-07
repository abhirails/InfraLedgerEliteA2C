import pytest
from apps.tender.models import Tender, TenderItem
from apps.estimator.models import ProjectEstimate
from apps.ssr.models import SSRVersion
from apps.core.models import Client

@pytest.mark.django_db
def test_tender_creation_from_estimate():
    tenant = Client.objects.create(name="Test", schema_name="test")
    ssr_v = SSRVersion.objects.create(tenant=tenant, name="SSR", version_number=1)
    estimate = ProjectEstimate.objects.create(
        tenant=tenant, ssr_version=ssr_v, title="Est", status='approved',
        location="L", department="D", funding_source="F"
    )
    
    from apps.tender.services.tender_service import TenderService
    from apps.user.models import User
    user = User.objects.create_user(username="u", tenant=tenant)
    
    service = TenderService()
    tender = service.create_tender_from_estimate(estimate, user, {"work_description": "Work"})
    
    assert tender.estimate == estimate
    assert tender.tender_number.startswith("TENDER-")
    assert tender.status == 'draft'
