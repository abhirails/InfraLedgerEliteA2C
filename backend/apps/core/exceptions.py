"""
apps/core/exceptions.py

Central DRF exception handler.
"""

from __future__ import annotations

import logging

from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from django.core.exceptions import ValidationError as DjangoValidationError

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    """
    Wrap DRF exceptions in the project's standard response shape.

    Keeps DRF's status codes, but returns:
      {success: false, error: str, detail: ...}
    """
    response = exception_handler(exc, context)

    if response is not None:
        detail = response.data
        message = None

        if isinstance(detail, dict):
            raw_detail = detail.get("detail") or detail.get("error")
            if not raw_detail:
                # Fallback: extract first error from dict
                for k, v in detail.items():
                    if isinstance(v, list) and v:
                        message = f"{k}: {v[0]}"
                        break
                    elif isinstance(v, str):
                        message = f"{k}: {v}"
                        break
            message = str(raw_detail) if raw_detail else (message or "Request failed")
        else:
            message = str(detail)

        response.data = {
            "success": False,
            "error": message,
            "detail": detail,
        }
        return response

    # Handle Django's native ValidationError (e.g. from model clean methods)
    if isinstance(exc, DjangoValidationError):
        return Response(
            {
                "success": False,
                "error": str(exc.message if hasattr(exc, "message") else exc),
                "detail": exc.message_dict if hasattr(exc, "message_dict") else str(exc),
            },
            status=status.HTTP_400_BAD_REQUEST,
        )

    view = context.get("view") if isinstance(context, dict) else None
    logger.exception(
        "Unhandled API exception in %s: %s",
        view.__class__.__name__ if view else "unknown view",
        str(exc)[:500],
    )
    return Response(
        {
            "success": False,
            "error": "Internal server error",
            "detail": {},
        },
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )
