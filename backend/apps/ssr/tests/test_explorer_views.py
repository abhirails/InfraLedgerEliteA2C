import pytest
from django.urls import reverse
from rest_framework import status
from apps.ssr.models import SSRSourceFile, SSRSheet
from apps.tenant.models import Tenant

from apps.user.models import User

@pytest.mark.django_db
def test_explorer_source_files(api_client, tenant):
    """Test retrieving source files via explorer"""
    user = User.objects.create_user(username="testuser", tenant=tenant)
    api_client.force_authenticate(user=user)
    
    SSRSourceFile.objects.create(tenant=tenant, file_name="test.xlsx", file_type="excel")
    
    url = '/api/ssr/explorer/source_files/'
    response = api_client.get(url)
    
    assert response.status_code == status.HTTP_200_OK
    assert len(response.data['data']) == 1
