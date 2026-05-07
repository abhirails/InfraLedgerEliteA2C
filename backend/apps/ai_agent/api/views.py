from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.ai_agent.models import AIConversation, AIMessage, AIKnowledgeBase
from apps.ai_agent.serializers import (
    AIConversationSerializer,
    AIMessageSerializer,
    AIKnowledgeBaseSerializer,
)
from apps.ai_agent.services.ai_service import AIService, SSRQueryService


class AIConversationViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = AIConversation.objects.all()
    serializer_class = AIConversationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return AIConversation.objects.filter(
            tenant=self.get_tenant(),
            user=self.request.user,
        ).order_by("-last_activity")

    @action(detail=True, methods=["post"])
    def send_message(self, request, pk=None):
        conversation = self.get_object()
        message_content = request.data.get("message", "")

        ai_service = AIService()
        try:
            ai_message = ai_service.send_message(
                conversation, message_content, request.user
            )
            return success_response(AIMessageSerializer(ai_message).data)
        except Exception as e:
            return error_response(str(e))

    @action(detail=False, methods=["post"])
    def new_conversation(self, request):
        conversation_type = request.data.get("type", "general")
        title = request.data.get("title", "New Conversation")

        ai_service = AIService()
        conversation = ai_service.create_conversation(
            self.get_tenant(), request.user, conversation_type, title
        )

        return success_response(
            AIConversationSerializer(conversation).data,
            status_code=status.HTTP_201_CREATED,
        )


class AIMessageViewSet(TenantScopedViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = AIMessage.objects.all()
    serializer_class = AIMessageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return AIMessage.objects.filter(
            tenant=self.get_tenant(),
            conversation_id=self.kwargs["conversation_pk"],
            conversation__user=self.request.user,
        ).order_by("created_at")


class SSRQueryViewSet(TenantScopedViewSetMixin, viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["post"])
    def find_items(self, request):
        query = request.data.get("query", "")
        filters = request.data.get("filters", {})

        ai_service = AIService()
        ssr_service = SSRQueryService(ai_service)

        try:
            items = ssr_service.find_ssr_items(self.get_tenant(), query, filters)
            from apps.ssr.serializers import SSRItemSerializer

            return success_response(
                SSRItemSerializer(items, many=True).data,
                message=f"Found {items.count()} items",
            )
        except Exception as e:
            return error_response(str(e))
