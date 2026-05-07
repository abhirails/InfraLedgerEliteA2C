from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ("ADMIN", "Administrator"),
        ("CE", "Chief Engineer"),
        ("SE", "Superintending Engineer"),
        ("EE", "Executive Engineer"),
        ("AE", "Assistant Engineer"),
        ("JE", "Junior Engineer"),
        ("CONTRACTOR", "Contractor"),
        ("VIEWER", "Viewer"),
    ]

    tenant = models.ForeignKey(
        "core.Client",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="users",
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="AE")
    department = models.CharField(max_length=200, blank=True)
    phone = models.CharField(max_length=20, blank=True)

    class Meta:
        db_table = "user_user"

    @property
    def is_admin(self):
        return self.role == "ADMIN" or self.is_superuser

    @property
    def can_approve(self):
        return self.role in ("ADMIN", "CE", "SE", "EE")

    @property
    def can_create_estimate(self):
        return self.role in ("ADMIN", "CE", "SE", "EE", "AE")

    @property
    def can_lock_estimate(self):
        return self.role in ("ADMIN", "CE", "SE")
