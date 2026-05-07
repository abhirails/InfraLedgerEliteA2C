"""
State Machine Enforcement for Django models.
Provides a class decorator that validates state transitions
before allowing save() operations.
"""

import logging
from functools import wraps
from django.core.exceptions import ValidationError

logger = logging.getLogger(__name__)


class StateTransitionError(ValidationError):
    """Raised when an invalid state transition is attempted."""
    pass


def enforce_state_transitions():
    """
    Class decorator that enforces allowed state transitions
    on Django models that define an `ALLOWED_TRANSITIONS` dict.

    Usage:
        @enforce_state_transitions()
        class Document(models.Model):
            ALLOWED_TRANSITIONS = {
                'UPLOADED': ['EXTRACTING', 'FAILED'],
                'EXTRACTING': ['AI_PROCESSING', 'FAILED'],
                'AI_PROCESSING': ['REVIEW', 'COMPLETED', 'FAILED'],
                'REVIEW': ['COMPLETED', 'REJECTED'],
                'FAILED': ['EXTRACTING', 'UPLOADED'],
                'COMPLETED': [],
                'REJECTED': [],
            }
            status = models.CharField(...)
    """

    def decorator(cls):
        original_save = cls.save
        original_init = cls.__init__

        # Store the allowed transitions on the class
        transitions = getattr(cls, "ALLOWED_TRANSITIONS", {})

        def patched_save(self, *args, **kwargs):
            if self.pk:
                # Existing object — check transition
                try:
                    old = cls.objects.get(pk=self.pk)
                except cls.DoesNotExist:
                    # New object being saved for first time with a preset pk
                    return original_save(self, *args, **kwargs)

                old_status = getattr(old, "status", None)
                new_status = getattr(self, "status", None)

                if old_status and new_status and old_status != new_status:
                    allowed = transitions.get(old_status, [])
                    if new_status not in allowed:
                        raise StateTransitionError(
                            f"Invalid transition: {old_status} → {new_status}. "
                            f"Allowed from {old_status}: {allowed}"
                        )

            return original_save(self, *args, **kwargs)

        cls.save = patched_save

        # Add a convenience method
        def transition_to(self, new_status: str, reason: str = "", **kwargs):
            """
            Transition to a new status with validation.
            Optionally update other fields via kwargs.
            """
            current = getattr(self, "status", None)
            allowed = transitions.get(current, [])

            if new_status not in allowed:
                raise StateTransitionError(
                    f"Invalid transition: {current} → {new_status}. "
                    f"Allowed from {current}: {allowed}"
                )

            self.status = new_status

            # Apply any additional kwargs
            for key, value in kwargs.items():
                if hasattr(self, key):
                    setattr(self, key, value)

            logger.info(
                "State transition: %s %s → %s (reason: %s)",
                self.__class__.__name__, current, new_status, reason,
            )
            self.save()
            return self

        cls.transition_to = transition_to

        # Add a query method
        def can_transition_to(self, new_status: str) -> bool:
            """Check if transition is allowed without performing it."""
            current = getattr(self, "status", None)
            return new_status in transitions.get(current, [])

        cls.can_transition_to = can_transition_to

        return cls

    return decorator
