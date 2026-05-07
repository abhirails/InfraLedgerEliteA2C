from functools import wraps
import logging
from django.conf import settings
from rest_framework.response import Response
from rest_framework import status
from apps.core.api.responses import error_response

logger = logging.getLogger(__name__)

def safe_action(description="Action"):
    \"\"\"
    Decorator for DRF viewset actions to provide consistent error handling.
    In DEBUG mode, re-raises exceptions for development.
    In PRODUCTION, catches all exceptions and returns a 500 error response.
    \"\"\"
    def decorator(func):
        @wraps(func)
        def wrapper(self, request, *args, **kwargs):
            try:
                return func(self, request, *args, **kwargs)
            except Exception as exc:
                logger.exception(f"Error in {description}: {str(exc)}")
                
                if settings.DEBUG:
                    # In development, let it crash so we see the traceback
                    raise
                
                # In production, return a clean error response
                return error_response(
                    f"An unexpected error occurred during {description.lower()}.",
                    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        return wrapper
    return decorator
