# backend/apps/ai_agent/services/ai_service.py
"""
AI Service — Gemini integration with cost tracking.
Uses UUID for conversation IDs to prevent collisions.
NOW ENFORCES per-tenant daily cost limits via TenantCostGuard.
"""

import uuid
import time
import logging
import os
from decimal import Decimal

from google import genai
from django.conf import settings
from django.utils import timezone

from apps.ai_agent.models import AIConversation, AIMessage
from apps.core.ai_resilience import TenantCostGuard  # FIX: removed unused AICostExceededException

logger = logging.getLogger(__name__)


class AIService:
    def __init__(self):
        api_key = getattr(settings, "GEMINI_API_KEY", None) or os.getenv("GEMINI_API_KEY")
        if api_key:
            self._client = genai.Client(api_key=api_key)
        else:
            self._client = None
            logger.warning("GEMINI_API_KEY not configured — AI calls will fail")

    def create_conversation(self, tenant, user, conversation_type, title, context=None):
        """Create a new AI conversation with a UUID-based ID (collision-proof)."""
        conversation_id = f"conv_{uuid.uuid4().hex[:16]}"
        return AIConversation.objects.create(
            tenant=tenant,
            user=user,
            conversation_id=conversation_id,
            conversation_type=conversation_type,
            title=title,
        )

    def send_message(self, conversation, message_content, user=None, template_name=None):
        """
        Sends a message to Gemini and tracks usage/cost.
        FIX: Now enforces per-tenant daily cost limit BEFORE making the API call.

        NOTE on cost tracking: check_and_reserve() performs a PRE-CHECK only —
        it does NOT deduct the estimated_cost from the budget. After the API call,
        record_cost() records the ACTUAL cost. There is no double-counting, but
        there is a TOCTOU race window between the check and the recording.
        For production hardening, consider using a Redis atomic decrement instead.
        """
        if not self._client:
            return AIMessage.objects.create(
                tenant=conversation.tenant,
                conversation=conversation,
                message_type="error",
                content="AI Client not configured",
            )

        # Reserve budget via append-only ledger
        estimated_cost = Decimal("0.05")
        reservation_id = TenantCostGuard.check_and_reserve(
            conversation.tenant_id, estimated_cost
        )

        if reservation_id is None:
            return AIMessage.objects.create(
                tenant=conversation.tenant,
                conversation=conversation,
                message_type="error",
                content="Daily AI usage limit reached for your organization. "
                        "Please try again tomorrow or contact your administrator.",
            )

        start_time = time.time()

        try:
            # Create user message
            AIMessage.objects.create(
                tenant=conversation.tenant,
                conversation=conversation,
                user=user,
                message_type="user",
                content=message_content,
            )

            response = self._client.models.generate_content(
                model="gemini-2.0-flash",
                contents=message_content
            )

            duration_ms = int((time.time() - start_time) * 1000)

            # Simple token estimation (approx 4 chars per token)
            input_tokens = len(message_content) // 4
            output_tokens = len(response.text) // 4
            total_tokens = input_tokens + output_tokens

            # Record actual cost via TenantCostGuard
            from apps.core.ai_resilience import MODEL_PRICING

            pricing = MODEL_PRICING.get("gemini-2.0-flash", MODEL_PRICING["gemini-2.0-flash"])
            prompt_cost = Decimal(str(input_tokens)) * pricing["prompt"] / 1000
            completion_cost = Decimal(str(output_tokens)) * pricing["completion"] / 1000

            # Confirm reservation with actual costs
            TenantCostGuard.record_cost(
                tenant_id=conversation.tenant_id,
                reservation_id=reservation_id,
                model_name="gemini-2.0-flash",
                operation_type="chat",
                prompt_tokens=input_tokens,
                completion_tokens=output_tokens,
                prompt_cost=prompt_cost,
                completion_cost=completion_cost,
                user_id=user.id if user else None,
            )

            ai_message = AIMessage.objects.create(
                tenant=conversation.tenant,
                conversation=conversation,
                message_type="assistant",
                content=response.text,
                response_time_ms=duration_ms,
                prompt_tokens=input_tokens,
                completion_tokens=output_tokens,
                total_tokens=total_tokens,
            )

            # Update conversation summary fields
            total_cost = prompt_cost + completion_cost
            conversation.total_messages += 2
            conversation.total_tokens += total_tokens
            conversation.actual_cost += total_cost
            conversation.last_activity = timezone.now()
            conversation.save(update_fields=[
                'total_messages', 'total_tokens', 'actual_cost', 'last_activity'
            ])

            return ai_message

        except Exception as e:
            # Cancel reservation on failure
            if reservation_id and reservation_id != "failopen":
                TenantCostGuard.cancel_reservation(conversation.tenant_id, reservation_id)
            logger.exception("AI generation failed: %s", str(e))
            return AIMessage.objects.create(
                tenant=conversation.tenant,
                conversation=conversation,
                message_type="error",
                content=f"Error: {str(e)}",
            )


# ── FIX: Add SSRQueryService (imported by api/views.py but was missing) ──

class SSRQueryService:
    """
    AI-powered SSR item search service.
    Uses natural language queries to find relevant SSR items.
    """

    def __init__(self, ai_service: AIService = None):
        self.ai_service = ai_service or AIService()

    def find_ssr_items(self, tenant, query: str, filters: dict = None):
        """
        Find SSR items matching a natural language query.
        Uses database search as primary method; AI enhancement is optional.
        """
        from apps.ssr.models import SSRItem
        from django.db.models import Q

        filters = filters or {}

        # Start with active SSR versions
        queryset = SSRItem.objects.filter(
            tenant=tenant,
            version__status="active",
        )

        # Apply keyword search
        if query:
            search_terms = query.split()
            q_objects = Q()
            for term in search_terms:
                q_objects |= Q(item_code__icontains=term)
                q_objects |= Q(description__icontains=term)
                q_objects |= Q(category__icontains=term)
                q_objects |= Q(chapter__icontains=term)
            queryset = queryset.filter(q_objects)

        # Apply filters
        if filters.get("category"):
            queryset = queryset.filter(category=filters["category"])
        if filters.get("chapter"):
            queryset = queryset.filter(chapter=filters["chapter"])
        if filters.get("min_rate"):
            queryset = queryset.filter(rate__gte=filters["min_rate"])
        if filters.get("max_rate"):
            queryset = queryset.filter(rate__lte=filters["max_rate"])
        if filters.get("department"):
            queryset = queryset.filter(version__department=filters["department"])

        # Limit results
        return queryset.select_related("version")[:50]
