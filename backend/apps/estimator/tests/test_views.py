import pytest
from django.urls import reverse
from rest_framework import status
from apps.estimator.models import ProjectEstimate
from apps.ssr.models import SSRVersion
from apps.user.models import User

@pytest.mark.django_db
def test_create_estimate_api(api_client, tenant):
    user = User.objects.create_user(username="testuser", tenant=tenant)
    api_client.force_authenticate(user=user)
    ssr_v = SSRVersion.objects.create(tenant=tenant, name="SSR 2024", version_number=1)
    
    url = '/api/estimator/estimates/'
    data = {
        "title": "API Project",
        "location": "City X",
        "department": "Irrigation",
        "estimate_type": "Original",
        "funding_source": "State Budget",
        "ssr_version": ssr_v.id
    }
    
    response = api_client.post(url, data)
    if response.status_code != status.HTTP_201_CREATED:
        print(response.data)
    assert response.status_code == status.HTTP_201_CREATED
    assert ProjectEstimate.objects.count() == 1
