"""
AI Resilience Engine — Production v4.

CHANGELOG v4:
  - Greatest() guards on all F() decrements to prevent negative balances
  - Batched expiry for scale
  - All financial arithmetic is protected against underflow
"""

import os
import time
import logging
import threading
from datetime import date, timedelta
from decimal import Decimal
from typing import Optional, Type, Any, List

from pydantic import BaseModel
from google import genai
from google.genai import types as genai_types

from django.db import models, transaction
from django.db.models import F, Value
from django.db.models.functions import Greatest
from django.conf import settings
from django.utils import timezone

logger = logging.getLogger(__name__)

MODEL_PRICING = {
    "gemini-2.0-flash": {"prompt": Decimal("0.00001"), "completion": Decimal("0.00003")},
    "gemini-2.0-flash-lite": {"prompt": Decimal("0.000005"), "completion": Decimal("0.000015")},
    "gemini-1.5-pro": {"prompt": Decimal("0.000125"), "completion": Decimal("0.000375")},
    "gemini-1.5-flash": {"prompt": Decimal("0.0000125"), "completion": Decimal("0.0000375")},
}

FALLBACK_CHAIN = ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-2.0-flash-lite"]
RESERVATION_TTL = timedelta(minutes=5)


class AICostExceededException(Exception):
    pass


class TenantCostGuard:

    @classmethod
    def _get_budget_model(cls):
        from apps.ai_agent.models import AIDailyBudget
        return AIDailyBudget

    @classmethod
    def _get_reservation_model(cls):
        from apps.ai_agent.models import AIReservation
        return AIReservation

    @classmethod
    def _get_tenant_model(cls):
        from apps.core.models import Client
        return Client

    @classmethod
    def check_and_reserve(cls, tenant_id: int, estimated_cost: Decimal) -> str:
        Budget = cls._get_budget_model()
        Reservation = cls._get_reservation_model()
        Client = cls._get_tenant_model()

        try:
            with transaction.atomic():
                budget, _created = Budget.objects.select_for_update().get_or_create(
                    tenant_id=tenant_id,
                    date=date.today(),
                    defaults={
                        "reserved_amount": Decimal("0"),
                        "confirmed_amount": Decimal("0"),
                    },
                )

                client = Client.objects.select_for_update().get(pk=tenant_id)
                daily_limit = client.daily_ai_cost_limit

                total_committed = budget.reserved_amount + budget.confirmed_amount
                if total_committed + estimated_cost > daily_limit:
                    logger.warning(
                        "Tenant %d AI budget exhausted: committed=%s + estimated=%s > limit=%s",
                        tenant_id, total_committed, estimated_cost, daily_limit,
                    )
                    raise AICostExceededException(
                        f"Daily AI budget exceeded for your organization. "
                        f"Committed: ${total_committed}, Estimated: ${estimated_cost}, "
                        f"Limit: ${daily_limit}"
                    )

                # Atomically increment reserved_amount
                Budget.objects.filter(pk=budget.pk).update(
                    reserved_amount=F("reserved_amount") + estimated_cost,
                    reservation_count=F("reservation_count") + 1,
                )

                reservation = Reservation.objects.create(
                    tenant_id=tenant_id,
                    status="pending",
                    estimated_cost=estimated_cost,
                    expires_at=timezone.now() + RESERVATION_TTL,
                )

                return str(reservation.reservation_id)

        except AICostExceededException:
            raise
        except Client.DoesNotExist:
            raise AICostExceededException(f"Tenant {tenant_id} not found")
        except Exception as e:
            logger.exception(
                "Cost reservation system FAILED for tenant %d: %s. FAILING CLOSED.",
                tenant_id, e,
            )
            raise AICostExceededException(
                "AI cost tracking system is temporarily unavailable. "
                "Your request has been rejected to prevent potential budget overruns. "
                "Please try again in a few moments."
            )

    @classmethod
    def record_cost(
        cls,
        tenant_id: int,
        reservation_id: str,
        model_name: str,
        operation_type: str,
        prompt_tokens: int,
        completion_tokens: int,
        prompt_cost: Decimal,
        completion_cost: Decimal,
        user_id: Optional[int] = None,
    ):
        Budget = cls._get_budget_model()
        Reservation = cls._get_reservation_model()
        total_cost = prompt_cost + completion_cost
        total_tokens = prompt_tokens + completion_tokens

        try:
            with transaction.atomic():
                reservation = Reservation.objects.select_for_update().get(
                    reservation_id=reservation_id,
                    tenant_id=tenant_id,
                    status="pending",
                )

                # FIX: Use Greatest() to prevent reserved_amount going negative
                # if cancel/expire already released part of this reservation
                Budget.objects.filter(
                    tenant_id=tenant_id,
                    date=date.today(),
                ).update(
                    reserved_amount=Greatest(
                        F("reserved_amount") - reservation.estimated_cost,
                        Value(Decimal("0")),
                    ),
                    confirmed_amount=F("confirmed_amount") + total_cost,
                    confirmed_count=F("confirmed_count") + 1,
                )

                reservation.status = "confirmed"
                reservation.model_name = model_name
                reservation.operation_type = operation_type
                reservation.prompt_tokens = prompt_tokens
                reservation.completion_tokens = completion_tokens
                reservation.total_tokens = total_tokens
                reservation.actual_prompt_cost = prompt_cost
                reservation.actual_completion_cost = completion_cost
                reservation.actual_total_cost = total_cost
                reservation.estimated_cost = Decimal("0")
                reservation.resolved_at = timezone.now()
                if user_id:
                    reservation.user_id = user_id
                reservation.save()

        except Reservation.DoesNotExist:
            logger.warning(
                "Reservation %s not found for tenant %d. Creating standalone record.",
                reservation_id, tenant_id,
            )
            try:
                with transaction.atomic():
                    Budget.objects.filter(
                        tenant_id=tenant_id,
                        date=date.today(),
                    ).update(
                        confirmed_amount=F("confirmed_amount") + total_cost,
                        confirmed_count=F("confirmed_count") + 1,
                    )
            except Exception:
                logger.exception("Failed to record standalone cost")

            Reservation.objects.create(
                tenant_id=tenant_id,
                user_id=user_id,
                status="confirmed",
                model_name=model_name,
                operation_type=operation_type,
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=total_tokens,
                actual_prompt_cost=prompt_cost,
                actual_completion_cost=completion_cost,
                actual_total_cost=total_cost,
                estimated_cost=Decimal("0"),
                resolved_at=timezone.now(),
                expires_at=timezone.now(),
            )

    @classmethod
    def cancel_reservation(cls, tenant_id: int, reservation_id: str):
        Budget = cls._get_budget_model()
        Reservation = cls._get_reservation_model()

        try:
            with transaction.atomic():
                reservation = Reservation.objects.select_for_update().get(
                    reservation_id=reservation_id,
                    tenant_id=tenant_id,
                    status="pending",
                )

                # FIX: Greatest() prevents negative if already partially released
                Budget.objects.filter(
                    tenant_id=tenant_id,
                    date=date.today(),
                ).update(
                    reserved_amount=Greatest(
                        F("reserved_amount") - reservation.estimated_cost,
                        Value(Decimal("0")),
                    ),
                )

                reservation.status = "cancelled"
                reservation.estimated_cost = Decimal("0")
                reservation.resolved_at = timezone.now()
                reservation.save()

        except Reservation.DoesNotExist:
            logger.debug(
                "Reservation %s not found for cancellation (tenant %d)",
                reservation_id, tenant_id,
            )

    @classmethod
    def _expire_stale(cls, tenant_id: int) -> int:
        Budget = cls._get_budget_model()
        Reservation = cls._get_reservation_model()
        now = timezone.now()

        with transaction.atomic():
            stale = list(Reservation.objects.filter(
                tenant_id=tenant_id,
                status="pending",
                expires_at__lt=now,
            ).values_list("id", "estimated_cost"))

            if not stale:
                return 0

            total_to_release = sum(ec for _, ec in stale)
            stale_ids = [sid for sid, _ in stale]

            # FIX: Greatest() prevents negative if some were already confirmed/cancelled
            Budget.objects.filter(
                tenant_id=tenant_id,
                date=date.today(),
            ).update(
                reserved_amount=Greatest(
                    F("reserved_amount") - total_to_release,
                    Value(Decimal("0")),
                ),
            )

            Reservation.objects.filter(id__in=stale_ids).update(
                status="expired",
                estimated_cost=Decimal("0"),
                resolved_at=now,
            )

            return len(stale_ids)

    @classmethod
    def expire_all_stale(cls, batch_size: int = 1000) -> int:
        """
        System-wide stale reservation cleanup.
        Processes in batches to avoid long-running transactions
        at CIDCO-scale (10k+ tenants).
        """
        Reservation = cls._get_reservation_model()
        Budget = cls._get_budget_model()
        now = timezone.now()

        total_expired = 0

        # Process tenants in batches
        tenant_ids = list(
            Reservation.objects.filter(
                status="pending",
                expires_at__lt=now,
            ).values_list("tenant_id", flat=True)
            .distinct()[:batch_size]
        )

        for tenant_id in tenant_ids:
            try:
                count = cls._expire_stale(tenant_id)
                total_expired += count
            except Exception as e:
                logger.error(
                    "Failed to expire stale reservations for tenant %d: %s",
                    tenant_id, str(e),
                )
                continue

        if total_expired:
            logger.info("System-wide: expired %d stale AI reservations", total_expired)
        return total_expired

    @classmethod
    def get_tenant_usage_today(cls, tenant_id: int) -> dict:
        Budget = cls._get_budget_model()
        try:
            budget = Budget.objects.get(tenant_id=tenant_id, date=date.today())
            return {
                "reserved_amount": budget.reserved_amount,
                "confirmed_amount": budget.confirmed_amount,
                "total_committed": budget.reserved_amount + budget.confirmed_amount,
                "reservation_count": budget.reservation_count,
                "confirmed_count": budget.confirmed_count,
            }
        except Budget.DoesNotExist:
            return {
                "reserved_amount": Decimal("0"),
                "confirmed_amount": Decimal("0"),
                "total_committed": Decimal("0"),
                "reservation_count": 0,
                "confirmed_count": 0,
            }


# ---------------------------------------------------------------------------
# Resilience Engine
# ---------------------------------------------------------------------------

class AIResilienceEngine:
    """Centralized AI call wrapper with fully atomic cost tracking."""

    def __init__(self):
        api_key = getattr(settings, "GEMINI_API_KEY", None) or os.getenv("GEMINI_API_KEY")
        if api_key:
            self._client = genai.Client(api_key=api_key)
        else:
            self._client = None
            logger.warning("GEMINI_API_KEY not configured — AI calls will fail")

    def call_and_validate(
        self,
        prompt: str,
        response_schema: Type[BaseModel],
        tenant_id: int,
        model: Optional[str] = None,
        max_retries: int = 3,
        timeout_seconds: int = 60,
        temperature: float = 0.2,
        files: Optional[list] = None,
        user_id: Optional[int] = None,
        operation_type: str = "general",
    ) -> Optional[BaseModel]:
        if not self._client:
            logger.error("AI client not initialized")
            return None

        # 1. Reserve budget (FULLY ATOMIC — raises on failure)
        estimated = Decimal("0.05")
        try:
            reservation_id = TenantCostGuard.check_and_reserve(tenant_id, estimated)
        except AICostExceededException:
            raise  # Propagate to caller

        # 2. Build model chain
        primary = model or FALLBACK_CHAIN[0]
        chain = [primary] + [m for m in FALLBACK_CHAIN if m != primary]

        # 3. Prepare contents
        contents = self._build_contents(prompt, files)

        # 4. Try each model
        last_error = None
        for model_name in chain:
            for attempt in range(1, max_retries + 1):
                try:
                    logger.info(
                        "AI call: model=%s attempt=%d/%d tenant=%d op=%s",
                        model_name, attempt, max_retries, tenant_id, operation_type,
                    )

                    start = time.time()
                    response = self._client.models.generate_content(
                        model=model_name,
                        contents=contents,
                        config=genai_types.GenerateContentConfig(
                            temperature=temperature,
                            response_mime_type="application/json",
                        ),
                    )
                    elapsed_ms = int((time.time() - start) * 1000)

                    result = self._parse_response(
                        response, response_schema, model_name, tenant_id,
                        elapsed_ms, user_id, operation_type, reservation_id,
                    )

                    if result is not None:
                        return result

                except Exception as exc:
                    last_error = exc
                    wait = 2 ** attempt
                    logger.warning(
                        "AI call failed: model=%s attempt=%d error=%s retry_in=%ds",
                        model_name, attempt, str(exc)[:200], wait,
                    )
                    if attempt < max_retries:
                        time.sleep(wait)

            logger.warning("Model %s exhausted retries, trying next fallback", model_name)

        # All models failed — release reservation
        TenantCostGuard.cancel_reservation(tenant_id, reservation_id)

        logger.error(
            "All AI models failed for tenant=%d op=%s last_error=%s",
            tenant_id, operation_type, str(last_error)[:500] if last_error else "unknown",
        )

        # Return None rather than raising — callers handle None gracefully
        return None

    def _build_contents(self, prompt: str, files: Optional[list] = None) -> list:
        """Build Gemini-compatible content parts."""
        parts = [prompt]

        if files:
            for f in files:
                parts.append(f)

        return parts

    def _parse_response(
        self,
        response,
        response_schema: Type[BaseModel],
        model_name: str,
        tenant_id: int,
        elapsed_ms: int,
        user_id: Optional[int],
        operation_type: str,
        reservation_id: str,
    ) -> Optional[BaseModel]:
        """Parse and validate the AI response, record costs."""
        try:
            raw_text = response.text
        except (AttributeError, ValueError) as exc:
            logger.warning("No text in AI response: %s", exc)
            return None

        if not raw_text or not raw_text.strip():
            logger.warning("Empty AI response text from model=%s", model_name)
            return None

        # Attempt to parse as JSON
        try:
            import json
            data = json.loads(raw_text)
        except json.JSONDecodeError:
            # Try to extract JSON from markdown code blocks
            import re
            json_match = re.search(r"```(?:json)?\s*(\{.*?\}|\[.*?\])\s*```", raw_text, re.DOTALL)
            if json_match:
                try:
                    data = json.loads(json_match.group(1))
                except json.JSONDecodeError:
                    logger.warning("Failed to parse extracted JSON from model=%s", model_name)
                    return None
            else:
                logger.warning("No JSON found in AI response from model=%s", model_name)
                return None

        # Validate against schema
        try:
            validated = response_schema.model_validate(data)
        except Exception as exc:
            logger.warning(
                "Schema validation failed for model=%s: %s", model_name, str(exc)[:300]
            )
            return None

        # Record cost
        try:
            usage = getattr(response, "usage_metadata", None) or {}
            prompt_tokens = getattr(usage, "prompt_token_count", 0) or 0
            completion_tokens = getattr(usage, "candidates_token_count", 0) or 0

            pricing = MODEL_PRICING.get(model_name, MODEL_PRICING["gemini-2.0-flash"])
            prompt_cost = Decimal(str(prompt_tokens)) * pricing["prompt"]
            completion_cost = Decimal(str(completion_tokens)) * pricing["completion"]

            TenantCostGuard.record_cost(
                tenant_id=tenant_id,
                reservation_id=reservation_id,
                model_name=model_name,
                operation_type=operation_type,
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                prompt_cost=prompt_cost,
                completion_cost=completion_cost,
                user_id=user_id,
            )
        except Exception as exc:
            logger.error("Failed to record AI cost (non-fatal): %s", exc)

        logger.info(
            "AI call success: model=%s tenant=%d op=%s elapsed=%dms",
            model_name, tenant_id, operation_type, elapsed_ms,
        )

        return validated

    def upload_file(self, path: str, display_name: str = "upload"):
        """Upload a file to Gemini for multimodal analysis."""
        if not self._client:
            raise RuntimeError("AI client not initialized")

        return self._client.files.upload(
            file=path,
            config={"display_name": display_name},
        )


# ── Module-level singleton ──

_engine: Optional[AIResilienceEngine] = None
_engine_lock = threading.Lock()


def get_resilience_engine() -> AIResilienceEngine:
    """Return the singleton resilience engine."""
    global _engine
    with _engine_lock:
        if _engine is None:
            _engine = AIResilienceEngine()
        return _engine


# Backward compatibility alias
AIResilience = AIResilienceEngine
