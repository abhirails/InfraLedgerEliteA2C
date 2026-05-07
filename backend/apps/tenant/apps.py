from django.apps import AppConfig


class TenantConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.tenant"
    verbose_name = "Tenant (Shim)"

    def ready(self):
        pass  # No models to register — all live in apps.core
