import pytest
from apps.ai_agent.models import AIConversation, AIMessage
from apps.core.models import Client
from apps.user.models import User

@pytest.mark.django_db
def test_conversation_creation():
    tenant = Client.objects.create(name="Test", schema_name="test")
    user = User.objects.create_user(username="u", tenant=tenant)
    
    from apps.ai_agent.services.ai_service import AIService
    service = AIService()
    
    conv = service.create_conversation(tenant, user, 'general', 'Test Chat')
    assert conv.tenant == tenant
    assert conv.user == user
    assert conv.title == 'Test Chat'
    assert conv.conversation_id.startswith('conv_')
