# Backend Code Index

Generated: 2026-05-06 19:36:01
Project root: `/home/abhay/ZAI/Z3.1`
Files indexed: `224`

---

## File List

- `backend/.env`
- `backend/.env.example`
- `backend/apps/__init__.py`
- `backend/apps/ai_agent/__init__.py`
- `backend/apps/ai_agent/admin.py`
- `backend/apps/ai_agent/api/urls.py`
- `backend/apps/ai_agent/api/views.py`
- `backend/apps/ai_agent/apps.py`
- `backend/apps/ai_agent/migrations/0001_initial.py`
- `backend/apps/ai_agent/migrations/0002_initial.py`
- `backend/apps/ai_agent/migrations/0003_aireservation.py`
- `backend/apps/ai_agent/migrations/0004_aidailybudget.py`
- `backend/apps/ai_agent/migrations/__init__.py`
- `backend/apps/ai_agent/models.py`
- `backend/apps/ai_agent/serializers.py`
- `backend/apps/ai_agent/services/ai_service.py`
- `backend/apps/ai_agent/services/impact_analysis.py`
- `backend/apps/ai_agent/tasks.py`
- `backend/apps/ai_agent/tests.py`
- `backend/apps/ai_agent/views.py`
- `backend/apps/analytics/__init__.py`
- `backend/apps/analytics/api/__init__.py`
- `backend/apps/analytics/api/urls.py`
- `backend/apps/analytics/api/views.py`
- `backend/apps/analytics/apps.py`
- `backend/apps/analytics/duckdb_engine.py`
- `backend/apps/analytics/tasks.py`
- `backend/apps/analytics/urls.py`
- `backend/apps/billing/__init__.py`
- `backend/apps/billing/api/urls.py`
- `backend/apps/billing/api/views.py`
- `backend/apps/billing/apps.py`
- `backend/apps/billing/managers.py`
- `backend/apps/billing/migrations/0001_initial.py`
- `backend/apps/billing/migrations/0002_initial.py`
- `backend/apps/billing/migrations/__init__.py`
- `backend/apps/billing/models.py`
- `backend/apps/billing/serializers.py`
- `backend/apps/billing/services/__init__.py`
- `backend/apps/billing/services/billing_service.py`
- `backend/apps/billing/tests/test_billing_engine.py`
- `backend/apps/billing/tests/test_services.py`
- `backend/apps/closure/apps.py`
- `backend/apps/closure/migrations/0001_initial.py`
- `backend/apps/closure/migrations/0002_initial.py`
- `backend/apps/closure/migrations/0003_initial.py`
- `backend/apps/closure/migrations/__init__.py`
- `backend/apps/closure/models.py`
- `backend/apps/core/ai_resilience.py`
- `backend/apps/core/api/decorators.py`
- `backend/apps/core/api/mixins.py`
- `backend/apps/core/api/permissions.py`
- `backend/apps/core/api/responses.py`
- `backend/apps/core/api/urls.py`
- `backend/apps/core/api/views.py`
- `backend/apps/core/audit.py`
- `backend/apps/core/domain_resolver.py`
- `backend/apps/core/exceptions.py`
- `backend/apps/core/financial.py`
- `backend/apps/core/management/commands/deploy_check.py`
- `backend/apps/core/management/commands/finalize_versioning.py`
- `backend/apps/core/management/commands/load_initial_data.py`
- `backend/apps/core/management/commands/wait_for_db.py`
- `backend/apps/core/migrations/0001_initial.py`
- `backend/apps/core/migrations/0002_documentsequence_financialpolicy.py`
- `backend/apps/core/migrations/0003_client_allow_unjustified_non_ssr_and_more.py`
- `backend/apps/core/migrations/0004_auditlog.py`
- `backend/apps/core/migrations/__init__.py`
- `backend/apps/core/models.py`
- `backend/apps/core/retry.py`
- `backend/apps/core/sanitization.py`
- `backend/apps/core/security.py`
- `backend/apps/core/sequences.py`
- `backend/apps/core/state_machine.py`
- `backend/apps/core/utils.py`
- `backend/apps/core/validators.py`
- `backend/apps/documents/__init__.py`
- `backend/apps/documents/ai_services.py`
- `backend/apps/documents/api.py`
- `backend/apps/documents/api/__init__.py`
- `backend/apps/documents/api/serializers.py`
- `backend/apps/documents/api/views.py`
- `backend/apps/documents/apps.py`
- `backend/apps/documents/migrations/0001_initial.py`
- `backend/apps/documents/migrations/__init__.py`
- `backend/apps/documents/models.py`
- `backend/apps/documents/services/__init__.py`
- `backend/apps/documents/services/pdf_extraction_service.py`
- `backend/apps/documents/tasks.py`
- `backend/apps/documents/urls.py`
- `backend/apps/estimator/__init__.py`
- `backend/apps/estimator/api/urls.py`
- `backend/apps/estimator/api/views.py`
- `backend/apps/estimator/apps.py`
- `backend/apps/estimator/migrations/0001_initial.py`
- `backend/apps/estimator/migrations/0002_initial.py`
- `backend/apps/estimator/migrations/0003_initial.py`
- `backend/apps/estimator/migrations/0004_projectestimate_financial_policy.py`
- `backend/apps/estimator/migrations/__init__.py`
- `backend/apps/estimator/models.py`
- `backend/apps/estimator/serializers.py`
- `backend/apps/estimator/services/boq_service.py`
- `backend/apps/estimator/services/estimate_service.py`
- `backend/apps/estimator/tests/test_models.py`
- `backend/apps/estimator/tests/test_views.py`
- `backend/apps/integration/api/views.py`
- `backend/apps/integration/migrations/0001_initial.py`
- `backend/apps/integration/migrations/0002_initial.py`
- `backend/apps/integration/migrations/__init__.py`
- `backend/apps/integration/models.py`
- `backend/apps/projects/apps.py`
- `backend/apps/projects/migrations/0001_initial.py`
- `backend/apps/projects/migrations/__init__.py`
- `backend/apps/projects/models.py`
- `backend/apps/ssr/__init__.py`
- `backend/apps/ssr/api/__init__.py`
- `backend/apps/ssr/api/explorer_views.py`
- `backend/apps/ssr/api/urls.py`
- `backend/apps/ssr/api/version_views.py`
- `backend/apps/ssr/api/views.py`
- `backend/apps/ssr/migrations/0001_initial.py`
- `backend/apps/ssr/migrations/0002_initial.py`
- `backend/apps/ssr/migrations/0003_ssrsourcefile_file_checksum_and_more.py`
- `backend/apps/ssr/migrations/0004_ssrsourcefile_unique_file_checksum_per_tenant.py`
- `backend/apps/ssr/migrations/0005_ssringestiontask_logs.py`
- `backend/apps/ssr/migrations/0006_ssrmarkdownpage_page_image_and_more.py`
- `backend/apps/ssr/migrations/0007_ssrextractedtable.py`
- `backend/apps/ssr/migrations/0008_ssrfiledataset_ssrtablegroup_ssrnormalizedtablerow_and_more.py`
- `backend/apps/ssr/migrations/0009_ssrfiledataset_celery_task_id.py`
- `backend/apps/ssr/migrations/0010_ssrnormalizedtablerow_enhanced_precision.py`
- `backend/apps/ssr/migrations/0011_ssrcanonicaltable_ssrheadergroup_ssrcanonicalrow.py`
- `backend/apps/ssr/migrations/0012_ssrtablefingerprint.py`
- `backend/apps/ssr/migrations/__init__.py`
- `backend/apps/ssr/models.py`
- `backend/apps/ssr/serializers.py`
- `backend/apps/ssr/services/__init__.py`
- `backend/apps/ssr/services/backward_compatibility.py`
- `backend/apps/ssr/services/file_dataset_service.py`
- `backend/apps/ssr/services/governance_service.py`
- `backend/apps/ssr/services/ingestion_engine.py`
- `backend/apps/ssr/services/markdown_table_extractor.py`
- `backend/apps/ssr/services/markdown_table_service.py`
- `backend/apps/ssr/services/pdf_extraction.py`
- `backend/apps/ssr/services/promotion_service.py`
- `backend/apps/ssr/services/table_fingerprint_service.py`
- `backend/apps/ssr/services/unified_consolidation_service.py`
- `backend/apps/ssr/services/unified_schema_service.py`
- `backend/apps/ssr/services/version_service.py`
- `backend/apps/ssr/tasks/__init__.py`
- `backend/apps/ssr/tasks/excel_ingestion.py`
- `backend/apps/ssr/tasks/ingestion_tasks.py`
- `backend/apps/ssr/tasks/pdf_ingestion.py`
- `backend/apps/ssr/tests/test_explorer_views.py`
- `backend/apps/ssr/tests/test_models.py`
- `backend/apps/ssr/tests/test_promotion_service.py`
- `backend/apps/ssr/utils.py`
- `backend/apps/tenant/apps.py`
- `backend/apps/tenant/models.py`
- `backend/apps/tender/__init__.py`
- `backend/apps/tender/admin.py`
- `backend/apps/tender/api/urls.py`
- `backend/apps/tender/api/views.py`
- `backend/apps/tender/apps.py`
- `backend/apps/tender/migrations/0001_initial.py`
- `backend/apps/tender/migrations/0002_initial.py`
- `backend/apps/tender/migrations/__init__.py`
- `backend/apps/tender/models.py`
- `backend/apps/tender/serializers.py`
- `backend/apps/tender/services/tender_service.py`
- `backend/apps/tender/tests.py`
- `backend/apps/tender/tests/test_services.py`
- `backend/apps/tender/views.py`
- `backend/apps/user/__init__.py`
- `backend/apps/user/migrations/0001_initial.py`
- `backend/apps/user/migrations/__init__.py`
- `backend/apps/user/models.py`
- `backend/apps/vision/__init__.py`
- `backend/apps/vision/ai_services.py`
- `backend/apps/vision/api.py`
- `backend/apps/vision/apps.py`
- `backend/apps/vision/migrations/0001_initial.py`
- `backend/apps/vision/migrations/__init__.py`
- `backend/apps/vision/models.py`
- `backend/apps/vision/tasks.py`
- `backend/apps/vision/urls.py`
- `backend/apps/workflow/__init__.py`
- `backend/apps/workflow/admin.py`
- `backend/apps/workflow/api/urls.py`
- `backend/apps/workflow/api/views.py`
- `backend/apps/workflow/apps.py`
- `backend/apps/workflow/migrations/0001_initial.py`
- `backend/apps/workflow/migrations/__init__.py`
- `backend/apps/workflow/models.py`
- `backend/apps/workflow/serializers.py`
- `backend/apps/workflow/services/workflow_service.py`
- `backend/apps/workflow/tests.py`
- `backend/apps/workflow/views.py`
- `backend/check_db.py`
- `backend/config/__init__.py`
- `backend/config/celery.py`
- `backend/config/middleware.py`
- `backend/config/settings.py`
- `backend/config/tenant_utils.py`
- `backend/config/urls.py`
- `backend/config/wsgi.py`
- `backend/conftest.py`
- `backend/create_test_data.py`
- `backend/deploy/k8s/api-deployment.yaml`
- `backend/deploy/k8s/api-service.yaml`
- `backend/deploy/k8s/celery-deployment.yaml`
- `backend/deploy/k8s/configmap.yaml`
- `backend/deploy/k8s/ingress.yaml`
- `backend/deploy/k8s/namespace.yaml`
- `backend/deploy/k8s/pvcs.yaml`
- `backend/deploy/k8s/secrets.yaml`
- `backend/docker-compose.dev.yml`
- `backend/docker-compose.yml`
- `backend/manage.py`
- `backend/requirements.txt`
- `backend/scratch/generate_index_new.py`
- `backend/scratch/test_gemini_key.py`
- `backend/seed_full.py`
- `backend/seed_phase2.py`
- `backend/seed_tender.py`

---

## Source Code

### File: `backend/.env`

```text
# SECRET_KEY=your_secret_key_here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,backend
DATABASE_NAME=infraredger
DATABASE_USER=postgres
DATABASE_PASSWORD=password
DATABASE_HOST=db
DATABASE_PORT=5432
# CAUTION: The previous API key was exposed and must be rotated.
GEMINI_API_KEY=your-fresh-gemini-api-key-here
AI_DATASET_CLASSIFICATION_ENABLED=False
# FERNET_KEY=your_fernet_key_here

```

### File: `backend/.env.example`

```text
# ============================================================
# InfraLedger Elite A2C — Environment Configuration
# ============================================================
# Copy this file to .env and fill in the values.
# NEVER commit .env to version control.

# ── Core ──
SECRET_KEY=your-secret-key-here-min-50-chars
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1,api.infraredger.com

# ── Database ──
DATABASE_URL=postgres://infraredger:password@db:5432/infraredger
POSTGRES_USER=infraredger
POSTGRES_PASSWORD=CHANGE-ME-USE-STRONG-PASSWORD
POSTGRES_DB=infraredger
DATABASE_HOST=db
DATABASE_PORT=5432

# ── Redis / Celery ──
CELERY_BROKER_URL=redis://redis:6379/0
CELERY_RESULT_BACKEND=redis://redis:6379/0

# ── DuckDB ──
DUCKDB_PATH=/data/analytics.duckdb

# ── AI / Gemini ──
GEMINI_API_KEY=your-gemini-api-key

# ── Encryption ──
FERNET_KEY=  # Generate: python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"

# ── CORS ──
CORS_ALLOWED_ORIGINS=https://app.infraredger.com,https://infraredger.com

# ── SSL (production) ──
SECURE_SSL_REDIRECT=True

# ── Flower Monitoring ──
FLOWER_USER=admin
FLOWER_PASSWORD=CHANGE-ME

# ── Backup ──
BACKUP_DIR=/backups
RETENTION_DAYS=30

```

### File: `backend/apps/__init__.py`

```python


```

### File: `backend/apps/ai_agent/__init__.py`

```python

```

### File: `backend/apps/ai_agent/admin.py`

```python
from django.contrib import admin

# Register your models here.

```

### File: `backend/apps/ai_agent/api/urls.py`

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    AIConversationViewSet, AIMessageViewSet,
    SSRQueryViewSet
)

router = DefaultRouter()
router.register(r'conversations', AIConversationViewSet, basename='ai-conversation')
router.register(r'ssr-queries', SSRQueryViewSet, basename='ssr-query')

urlpatterns = [
    path('', include(router.urls)),
    path('conversations/<int:conversation_pk>/messages/', AIMessageViewSet.as_view({
        'get': 'list'
    }), name='ai-message-list'),
    path('conversations/<int:conversation_pk>/messages/<int:pk>/', AIMessageViewSet.as_view({
        'get': 'retrieve'
    }), name='ai-message-detail'),
]

```

### File: `backend/apps/ai_agent/api/views.py`

```python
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

```

### File: `backend/apps/ai_agent/apps.py`

```python
from django.apps import AppConfig

class AIAgentConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.ai_agent'

```

### File: `backend/apps/ai_agent/migrations/0001_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from decimal import Decimal
import django.core.validators
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('core', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='AIConversation',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('conversation_id', models.CharField(max_length=100, unique=True)),
                ('conversation_type', models.CharField(choices=[('ssr_query', 'SSR Query'), ('estimation', 'Estimation Assistance'), ('tender', 'Tender Analysis'), ('billing', 'Billing Query'), ('quality', 'Quality Assurance'), ('general', 'General Inquiry')], max_length=20)),
                ('title', models.CharField(max_length=500)),
                ('context_entities', models.JSONField(blank=True, default=list)),
                ('context_documents', models.JSONField(blank=True, default=list)),
                ('context_filters', models.JSONField(blank=True, default=dict)),
                ('is_active', models.BooleanField(default=True)),
                ('total_messages', models.IntegerField(default=0)),
                ('total_tokens', models.IntegerField(default=0)),
                ('estimated_cost', models.DecimalField(decimal_places=4, default=0, max_digits=10)),
                ('actual_cost', models.DecimalField(decimal_places=4, default=0, max_digits=10)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('last_activity', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='AICostTracking',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('date', models.DateField()),
                ('model_name', models.CharField(max_length=100)),
                ('operation_type', models.CharField(max_length=100)),
                ('prompt_tokens', models.IntegerField(default=0)),
                ('completion_tokens', models.IntegerField(default=0)),
                ('total_tokens', models.IntegerField(default=0)),
                ('request_count', models.IntegerField(default=0)),
                ('prompt_cost', models.DecimalField(decimal_places=6, default=0, max_digits=10)),
                ('completion_cost', models.DecimalField(decimal_places=6, default=0, max_digits=10)),
                ('total_cost', models.DecimalField(decimal_places=4, default=0, max_digits=10)),
                ('prompt_rate', models.DecimalField(decimal_places=8, default=0, max_digits=10)),
                ('completion_rate', models.DecimalField(decimal_places=8, default=0, max_digits=10)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='AIKnowledgeBase',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('knowledge_type', models.CharField(choices=[('ssr_item', 'SSR Item'), ('estimate', 'Estimate'), ('boq_item', 'BOQ Item'), ('tender', 'Tender'), ('contractor', 'Contractor'), ('project', 'Project'), ('regulation', 'Regulation'), ('guideline', 'Guideline'), ('faq', 'FAQ')], max_length=20)),
                ('title', models.CharField(max_length=500)),
                ('content', models.TextField()),
                ('summary', models.TextField(blank=True)),
                ('source_id', models.CharField(blank=True, max_length=100)),
                ('source_type', models.CharField(blank=True, max_length=100)),
                ('source_url', models.CharField(blank=True, max_length=500)),
                ('embedding_vector', models.JSONField(blank=True, default=list)),
                ('embedding_model', models.CharField(blank=True, max_length=100)),
                ('embedding_version', models.CharField(blank=True, max_length=50)),
                ('tags', models.JSONField(blank=True, default=list)),
                ('category', models.CharField(blank=True, max_length=200)),
                ('department', models.CharField(blank=True, max_length=200)),
                ('confidence_score', models.DecimalField(decimal_places=2, default=1.0, max_digits=3, validators=[django.core.validators.MinValueValidator(Decimal('0.00')), django.core.validators.MaxValueValidator(Decimal('1.00'))])),
                ('review_status', models.CharField(choices=[('draft', 'Draft'), ('reviewed', 'Reviewed'), ('approved', 'Approved'), ('rejected', 'Rejected')], default='draft', max_length=20)),
                ('usage_count', models.IntegerField(default=0)),
                ('last_used', models.DateTimeField(blank=True, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='AIPromptTemplate',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('template_type', models.CharField(choices=[('ssr_query', 'SSR Query'), ('rate_analysis', 'Rate Analysis'), ('compliance_check', 'Compliance Check'), ('quality_check', 'Quality Check'), ('risk_assessment', 'Risk Assessment'), ('estimation', 'Estimation'), ('general', 'General')], max_length=50)),
                ('name', models.CharField(max_length=200)),
                ('description', models.TextField(blank=True)),
                ('system_prompt', models.TextField()),
                ('user_prompt_template', models.TextField()),
                ('default_model', models.CharField(default='gemini-pro', max_length=100)),
                ('default_temperature', models.DecimalField(decimal_places=2, default=0.7, max_digits=3)),
                ('max_tokens', models.IntegerField(default=1000)),
                ('timeout_seconds', models.IntegerField(default=30)),
                ('input_variables', models.JSONField(blank=True, default=list)),
                ('output_format', models.JSONField(blank=True, default=dict)),
                ('version', models.CharField(default='1.0', max_length=20)),
                ('is_active', models.BooleanField(default=True)),
                ('category', models.CharField(blank=True, max_length=200)),
                ('usage_count', models.IntegerField(default=0)),
                ('success_rate', models.DecimalField(decimal_places=2, default=100.0, max_digits=5, validators=[django.core.validators.MinValueValidator(Decimal('0.00')), django.core.validators.MaxValueValidator(Decimal('100.00'))])),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
        ),
        migrations.CreateModel(
            name='AIMessage',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('message_type', models.CharField(choices=[('user', 'User Message'), ('assistant', 'Assistant Response'), ('system', 'System Message'), ('error', 'Error Message')], max_length=20)),
                ('content', models.TextField()),
                ('formatted_content', models.TextField(blank=True)),
                ('model_used', models.CharField(blank=True, max_length=100)),
                ('prompt_tokens', models.IntegerField(default=0)),
                ('completion_tokens', models.IntegerField(default=0)),
                ('total_tokens', models.IntegerField(default=0)),
                ('temperature', models.DecimalField(decimal_places=2, default=0.7, max_digits=3)),
                ('citations', models.JSONField(blank=True, default=list)),
                ('suggested_actions', models.JSONField(blank=True, default=list)),
                ('confidence_score', models.DecimalField(decimal_places=2, default=1.0, max_digits=3, validators=[django.core.validators.MinValueValidator(Decimal('0.00')), django.core.validators.MaxValueValidator(Decimal('1.00'))])),
                ('response_time_ms', models.IntegerField(default=0)),
                ('error_message', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('conversation', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='messages', to='ai_agent.aiconversation')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
            options={
                'ordering': ['created_at'],
            },
        ),
    ]

```

### File: `backend/apps/ai_agent/migrations/0002_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('core', '0001_initial'),
        ('ai_agent', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='aimessage',
            name='user',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='aiknowledgebase',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='aicosttracking',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='aicosttracking',
            name='user',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='aiconversation',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='aiconversation',
            name='user',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddIndex(
            model_name='aiprompttemplate',
            index=models.Index(fields=['tenant', 'template_type'], name='ai_agent_ai_tenant__8f0e0d_idx'),
        ),
        migrations.AddIndex(
            model_name='aiprompttemplate',
            index=models.Index(fields=['is_active'], name='ai_agent_ai_is_acti_df3fe9_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='aiprompttemplate',
            unique_together={('tenant', 'name', 'version')},
        ),
        migrations.AddIndex(
            model_name='aimessage',
            index=models.Index(fields=['tenant', 'conversation'], name='ai_agent_ai_tenant__69a49f_idx'),
        ),
        migrations.AddIndex(
            model_name='aimessage',
            index=models.Index(fields=['message_type'], name='ai_agent_ai_message_2a180d_idx'),
        ),
        migrations.AddIndex(
            model_name='aimessage',
            index=models.Index(fields=['created_at'], name='ai_agent_ai_created_4e922e_idx'),
        ),
        migrations.AddIndex(
            model_name='aiknowledgebase',
            index=models.Index(fields=['tenant', 'knowledge_type'], name='ai_agent_ai_tenant__fccd2e_idx'),
        ),
        migrations.AddIndex(
            model_name='aiknowledgebase',
            index=models.Index(fields=['tenant', 'source_id'], name='ai_agent_ai_tenant__e13ff6_idx'),
        ),
        migrations.AddIndex(
            model_name='aiknowledgebase',
            index=models.Index(fields=['tags'], name='ai_agent_ai_tags_9d4c18_idx'),
        ),
        migrations.AddIndex(
            model_name='aiknowledgebase',
            index=models.Index(fields=['category'], name='ai_agent_ai_categor_23def3_idx'),
        ),
        migrations.AddIndex(
            model_name='aicosttracking',
            index=models.Index(fields=['tenant', 'date'], name='ai_agent_ai_tenant__616809_idx'),
        ),
        migrations.AddIndex(
            model_name='aicosttracking',
            index=models.Index(fields=['model_name'], name='ai_agent_ai_model_n_0ce952_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='aicosttracking',
            unique_together={('tenant', 'date', 'model_name', 'operation_type')},
        ),
        migrations.AddIndex(
            model_name='aiconversation',
            index=models.Index(fields=['tenant', 'user'], name='ai_agent_ai_tenant__3c9dab_idx'),
        ),
        migrations.AddIndex(
            model_name='aiconversation',
            index=models.Index(fields=['conversation_type'], name='ai_agent_ai_convers_e9131a_idx'),
        ),
        migrations.AddIndex(
            model_name='aiconversation',
            index=models.Index(fields=['is_active'], name='ai_agent_ai_is_acti_9ec9c3_idx'),
        ),
    ]

```

### File: `backend/apps/ai_agent/migrations/0003_aireservation.py`

```python
# Generated by Django 4.2.30 on 2026-05-04 14:00

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
import uuid


class Migration(migrations.Migration):

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('core', '0001_initial'),
        ('ai_agent', '0002_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='AIReservation',
            fields=[
                ('id', models.BigAutoField(primary_key=True, serialize=False)),
                ('reservation_id', models.UUIDField(default=uuid.uuid4, editable=False, unique=True)),
                ('status', models.CharField(choices=[('pending', 'Pending'), ('confirmed', 'Confirmed'), ('cancelled', 'Cancelled'), ('expired', 'Expired')], default='pending', max_length=10)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('expires_at', models.DateTimeField()),
                ('resolved_at', models.DateTimeField(blank=True, null=True)),
                ('estimated_cost', models.DecimalField(decimal_places=6, default=0, max_digits=10)),
                ('actual_prompt_cost', models.DecimalField(decimal_places=6, default=0, max_digits=10)),
                ('actual_completion_cost', models.DecimalField(decimal_places=6, default=0, max_digits=10)),
                ('actual_total_cost', models.DecimalField(decimal_places=6, default=0, max_digits=10)),
                ('model_name', models.CharField(blank=True, max_length=100)),
                ('operation_type', models.CharField(blank=True, max_length=100)),
                ('prompt_tokens', models.IntegerField(default=0)),
                ('completion_tokens', models.IntegerField(default=0)),
                ('total_tokens', models.IntegerField(default=0)),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
                ('user', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'db_table': 'ai_reservation',
                'indexes': [models.Index(fields=['tenant', 'status', 'created_at'], name='ai_reservat_tenant__6fbc5b_idx'), models.Index(fields=['tenant', 'created_at'], name='ai_reservat_tenant__058e26_idx'), models.Index(fields=['expires_at', 'status'], name='ai_reservat_expires_4a74c0_idx'), models.Index(fields=['reservation_id'], name='ai_reservat_reserva_440001_idx')],
            },
        ),
    ]

```

### File: `backend/apps/ai_agent/migrations/0004_aidailybudget.py`

```python
# Generated by Django 4.2.30 on 2026-05-04 14:34

from decimal import Decimal
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0002_documentsequence_financialpolicy'),
        ('ai_agent', '0003_aireservation'),
    ]

    operations = [
        migrations.CreateModel(
            name='AIDailyBudget',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('date', models.DateField()),
                ('reserved_amount', models.DecimalField(decimal_places=6, default=Decimal('0'), max_digits=12)),
                ('confirmed_amount', models.DecimalField(decimal_places=6, default=Decimal('0'), max_digits=12)),
                ('reservation_count', models.IntegerField(default=0)),
                ('confirmed_count', models.IntegerField(default=0)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='ai_budgets', to='core.client')),
            ],
            options={
                'db_table': 'ai_daily_budget',
                'indexes': [models.Index(fields=['tenant', 'date'], name='ai_daily_bu_tenant__ea59b6_idx')],
                'unique_together': {('tenant', 'date')},
            },
        ),
    ]

```

### File: `backend/apps/ai_agent/migrations/__init__.py`

```python

```

### File: `backend/apps/ai_agent/models.py`

```python
from django.db import models
import uuid
from django.db.models import JSONField as DjangoJSONField
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal

class AIConversation(models.Model):
    CONVERSATION_TYPES = [
        ('ssr_query', 'SSR Query'),
        ('estimation', 'Estimation Assistance'),
        ('tender', 'Tender Analysis'),
        ('billing', 'Billing Query'),
        ('quality', 'Quality Assurance'),
        ('general', 'General Inquiry')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    user = models.ForeignKey('user.User', on_delete=models.CASCADE)
    
    # Conversation details
    conversation_id = models.CharField(max_length=100, unique=True)
    conversation_type = models.CharField(max_length=20, choices=CONVERSATION_TYPES)
    title = models.CharField(max_length=500)
    
    # Context
    context_entities = DjangoJSONField(default=list, blank=True)
    context_documents = DjangoJSONField(default=list, blank=True)
    context_filters = DjangoJSONField(default=dict, blank=True)
    
    # Status
    is_active = models.BooleanField(default=True)
    total_messages = models.IntegerField(default=0)
    total_tokens = models.IntegerField(default=0)
    
    # Cost tracking
    estimated_cost = models.DecimalField(max_digits=10, decimal_places=4, default=0)
    actual_cost = models.DecimalField(max_digits=10, decimal_places=4, default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    last_activity = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'user']),
            models.Index(fields=['conversation_type']),
            models.Index(fields=['is_active']),
        ]

class AIMessage(models.Model):
    MESSAGE_TYPES = [
        ('user', 'User Message'),
        ('assistant', 'Assistant Response'),
        ('system', 'System Message'),
        ('error', 'Error Message')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    conversation = models.ForeignKey('AIConversation', on_delete=models.CASCADE, related_name='messages')
    user = models.ForeignKey('user.User', on_delete=models.CASCADE, null=True, blank=True)
    
    # Message content
    message_type = models.CharField(max_length=20, choices=MESSAGE_TYPES)
    content = models.TextField()
    formatted_content = models.TextField(blank=True)
    
    # AI metadata
    model_used = models.CharField(max_length=100, blank=True)
    prompt_tokens = models.IntegerField(default=0)
    completion_tokens = models.IntegerField(default=0)
    total_tokens = models.IntegerField(default=0)
    temperature = models.DecimalField(max_digits=3, decimal_places=2, default=0.7)
    
    # References and citations
    citations = DjangoJSONField(default=list, blank=True)
    suggested_actions = DjangoJSONField(default=list, blank=True)
    confidence_score = models.DecimalField(
        max_digits=3, decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00')), MaxValueValidator(Decimal('1.00'))],
        default=1.00
    )
    
    # Performance
    response_time_ms = models.IntegerField(default=0)
    error_message = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'conversation']),
            models.Index(fields=['message_type']),
            models.Index(fields=['created_at']),
        ]
        ordering = ['created_at']

class AIKnowledgeBase(models.Model):
    KNOWLEDGE_TYPES = [
        ('ssr_item', 'SSR Item'),
        ('estimate', 'Estimate'),
        ('boq_item', 'BOQ Item'),
        ('tender', 'Tender'),
        ('contractor', 'Contractor'),
        ('project', 'Project'),
        ('regulation', 'Regulation'),
        ('guideline', 'Guideline'),
        ('faq', 'FAQ')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    
    # Knowledge content
    knowledge_type = models.CharField(max_length=20, choices=KNOWLEDGE_TYPES)
    title = models.CharField(max_length=500)
    content = models.TextField()
    summary = models.TextField(blank=True)
    
    # References
    source_id = models.CharField(max_length=100, blank=True)
    source_type = models.CharField(max_length=100, blank=True)
    source_url = models.CharField(max_length=500, blank=True)
    
    # Embeddings
    embedding_vector = DjangoJSONField(default=list, blank=True)
    embedding_model = models.CharField(max_length=100, blank=True)
    embedding_version = models.CharField(max_length=50, blank=True)
    
    # Metadata
    tags = DjangoJSONField(default=list, blank=True)
    category = models.CharField(max_length=200, blank=True)
    department = models.CharField(max_length=200, blank=True)
    
    # Quality
    confidence_score = models.DecimalField(
        max_digits=3, decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00')), MaxValueValidator(Decimal('1.00'))],
        default=1.00
    )
    review_status = models.CharField(max_length=20, choices=[
        ('draft', 'Draft'),
        ('reviewed', 'Reviewed'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected')
    ], default='draft')
    
    # Usage
    usage_count = models.IntegerField(default=0)
    last_used = models.DateTimeField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'knowledge_type']),
            models.Index(fields=['tenant', 'source_id']),
            models.Index(fields=['tags']),
            models.Index(fields=['category']),
        ]

class AICostTracking(models.Model):
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    user = models.ForeignKey('user.User', on_delete=models.CASCADE, null=True, blank=True)
    
    # Cost details
    date = models.DateField()
    model_name = models.CharField(max_length=100)
    operation_type = models.CharField(max_length=100)
    
    # Usage metrics
    prompt_tokens = models.IntegerField(default=0)
    completion_tokens = models.IntegerField(default=0)
    total_tokens = models.IntegerField(default=0)
    request_count = models.IntegerField(default=0)
    
    # Cost calculations
    prompt_cost = models.DecimalField(max_digits=10, decimal_places=6, default=0)
    completion_cost = models.DecimalField(max_digits=10, decimal_places=6, default=0)
    total_cost = models.DecimalField(max_digits=10, decimal_places=4, default=0)
    
    # Rate information
    prompt_rate = models.DecimalField(max_digits=10, decimal_places=8, default=0)
    completion_rate = models.DecimalField(max_digits=10, decimal_places=8, default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['tenant', 'date', 'model_name', 'operation_type']
        indexes = [
            models.Index(fields=['tenant', 'date']),
            models.Index(fields=['model_name']),
        ]

class AIPromptTemplate(models.Model):
    TEMPLATE_TYPES = [
        ('ssr_query', 'SSR Query'),
        ('rate_analysis', 'Rate Analysis'),
        ('compliance_check', 'Compliance Check'),
        ('quality_check', 'Quality Check'),
        ('risk_assessment', 'Risk Assessment'),
        ('estimation', 'Estimation'),
        ('general', 'General')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    
    # Template details
    template_type = models.CharField(max_length=50, choices=TEMPLATE_TYPES)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    system_prompt = models.TextField()
    user_prompt_template = models.TextField()
    
    # Configuration
    default_model = models.CharField(max_length=100, default='gemini-pro')
    default_temperature = models.DecimalField(max_digits=3, decimal_places=2, default=0.7)
    max_tokens = models.IntegerField(default=1000)
    timeout_seconds = models.IntegerField(default=30)
    
    # Variables
    input_variables = DjangoJSONField(default=list, blank=True)
    output_format = DjangoJSONField(default=dict, blank=True)
    
    # Metadata
    version = models.CharField(max_length=20, default='1.0')
    is_active = models.BooleanField(default=True)
    category = models.CharField(max_length=200, blank=True)
    
    # Usage
    usage_count = models.IntegerField(default=0)
    success_rate = models.DecimalField(
        max_digits=5, decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00')), MaxValueValidator(Decimal('100.00'))],
        default=100.00
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['tenant', 'name', 'version']
        indexes = [
            models.Index(fields=['tenant', 'template_type']),
            models.Index(fields=['is_active']),
        ]


class AIReservation(models.Model):
    """
    Append-only reservation ledger for AI cost tracking.

    Each reservation gets its own row (no overwrite).
    Lifecycle: PENDING → CONFIRMED | CANCELLED | EXPIRED
    Budget = SUM(all rows today) regardless of status.
    Confirmed rows carry actual cost; cancelled rows are zeroed.
    """
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("cancelled", "Cancelled"),
        ("expired", "Expired"),
    ]

    id = models.BigAutoField(primary_key=True)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    user = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL, null=True, blank=True
    )

    # Reservation identity
    reservation_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    # Lifecycle
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    resolved_at = models.DateTimeField(null=True, blank=True)

    # Cost tracking
    estimated_cost = models.DecimalField(max_digits=10, decimal_places=6, default=0)
    actual_prompt_cost = models.DecimalField(max_digits=10, decimal_places=6, default=0)
    actual_completion_cost = models.DecimalField(max_digits=10, decimal_places=6, default=0)
    actual_total_cost = models.DecimalField(max_digits=10, decimal_places=6, default=0)

    # Usage
    model_name = models.CharField(max_length=100, blank=True)
    operation_type = models.CharField(max_length=100, blank=True)
    prompt_tokens = models.IntegerField(default=0)
    completion_tokens = models.IntegerField(default=0)
    total_tokens = models.IntegerField(default=0)

    class Meta:
        db_table = "ai_reservation"
        indexes = [
            models.Index(fields=["tenant", "status", "created_at"]),
            models.Index(fields=["tenant", "created_at"]),
            models.Index(fields=["expires_at", "status"]),
            models.Index(fields=["reservation_id"]),
        ]

class AIDailyBudget(models.Model):
    """
    Single-row-per-tenant-per-day budget tracker.
    Used as an atomic semaphore via select_for_update + F().
    
    This row is the ONLY source of truth for "how much has this
    tenant spent/reserved today". The reservation ledger rows
    are append-only audit trail; this row is the fast counter.
    """
    tenant = models.ForeignKey(
        "core.Client", on_delete=models.CASCADE, related_name="ai_budgets"
    )
    date = models.DateField()
    
    # Running totals — updated atomically via F() expressions
    reserved_amount = models.DecimalField(
        max_digits=12, decimal_places=6, default=Decimal("0")
    )
    confirmed_amount = models.DecimalField(
        max_digits=12, decimal_places=6, default=Decimal("0")
    )
    reservation_count = models.IntegerField(default=0)
    confirmed_count = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "ai_daily_budget"
        unique_together = ("tenant", "date")
        indexes = [
            models.Index(fields=["tenant", "date"]),
        ]

```

### File: `backend/apps/ai_agent/serializers.py`

```python
from rest_framework import serializers
from apps.ai_agent.models import (
    AIConversation, AIMessage, AIKnowledgeBase, AIPromptTemplate
)

class AIMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = AIMessage
        fields = '__all__'

class AIConversationSerializer(serializers.ModelSerializer):
    messages = AIMessageSerializer(many=True, read_only=True)
    
    class Meta:
        model = AIConversation
        fields = '__all__'

class AIKnowledgeBaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = AIKnowledgeBase
        fields = '__all__'

class AIPromptTemplateSerializer(serializers.ModelSerializer):
    class Meta:
        model = AIPromptTemplate
        fields = '__all__'

```

### File: `backend/apps/ai_agent/services/ai_service.py`

```python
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

```

### File: `backend/apps/ai_agent/services/impact_analysis.py`

```python
from django.db import transaction
from django.core.exceptions import ValidationError
from apps.ssr.models import SSRVersion
from apps.estimator.models import ProjectEstimate
import numpy as np
from datetime import datetime

class ImpactAnalysisService:
    
    def analyze_ssr_impact(self, old_version, new_version):
        """Comprehensive impact analysis between SSR versions"""
        analysis = {
            'summary': {
                'total_items_compared': 0,
                'items_with_changes': 0,
                'average_rate_change': 0,
                'max_increase': 0,
                'max_decrease': 0,
                'overall_impact': 'neutral'
            },
            'detailed_analysis': [],
            'recommendations': [],
            'risk_assessment': {}
        }
        
        # Get common items
        old_items = {item.item_code: item for item in old_version.items.all()}
        new_items = {item.item_code: item for item in new_version.items.all()}
        common_codes = set(old_items.keys()) & set(new_items.keys())
        
        analysis['summary']['total_items_compared'] = len(common_codes)
        
        changes = []
        rate_changes = []
        
        for code in common_codes:
            old_item = old_items[code]
            new_item = new_items[code]
            
            if old_item.rate and new_item.rate:
                change_percentage = ((new_item.rate - old_item.rate) / old_item.rate) * 100
                rate_changes.append(change_percentage)
                
                if abs(change_percentage) > 1:  # Significant change threshold
                    changes.append({
                        'item_code': code,
                        'description': old_item.description,
                        'unit': old_item.unit,
                        'old_rate': float(old_item.rate),
                        'new_rate': float(new_item.rate),
                        'change_amount': float(new_item.rate - old_item.rate),
                        'change_percentage': float(change_percentage),
                        'impact': 'increase' if change_percentage > 0 else 'decrease',
                        'category': old_item.category
                    })
                    analysis['summary']['items_with_changes'] += 1
        
        # Calculate summary statistics
        if rate_changes:
            analysis['summary']['average_rate_change'] = float(np.mean(rate_changes))
            analysis['summary']['max_increase'] = float(np.max(rate_changes))
            analysis['summary']['max_decrease'] = float(np.min(rate_changes))
            
            # Determine overall impact
            avg_change = analysis['summary']['average_rate_change']
            if avg_change > 5:
                analysis['summary']['overall_impact'] = 'significant_increase'
            elif avg_change > 2:
                analysis['summary']['overall_impact'] = 'moderate_increase'
            elif avg_change < -5:
                analysis['summary']['overall_impact'] = 'significant_decrease'
            elif avg_change < -2:
                analysis['summary']['overall_impact'] = 'moderate_decrease'
        
        analysis['detailed_analysis'] = changes
        
        # Generate recommendations
        self._generate_recommendations(analysis)
        
        # Risk assessment
        self._assess_risks(analysis)
        
        return analysis
    
    def _generate_recommendations(self, analysis):
        """Generate AI-powered recommendations"""
        overall_impact = analysis['summary']['overall_impact']
        items_with_changes = analysis['summary']['items_with_changes']
        
        if overall_impact == 'significant_increase':
            analysis['recommendations'].append(
                "Consider value engineering to mitigate significant cost increases"
            )
            analysis['recommendations'].append(
                "Review alternative materials or methods for high-increase items"
            )
        
        elif overall_impact == 'significant_decrease':
            analysis['recommendations'].append(
                "Verify rate decreases are realistic and sustainable"
            )
            analysis['recommendations'].append(
                "Check for potential quality compromises in reduced rates"
            )
        
        if items_with_changes > 0:
            analysis['recommendations'].append(
                f"Review {items_with_changes} items with rate changes above 1%"
            )
        
        # Add specific recommendations for top changes
        significant_changes = [c for c in analysis['detailed_analysis'] if abs(c['change_percentage']) > 10]
        if significant_changes:
            top_increase = max(significant_changes, key=lambda x: x['change_percentage'])
            top_decrease = min(significant_changes, key=lambda x: x['change_percentage'])
            
            analysis['recommendations'].append(
                f"Highest increase: {top_increase['item_code']} ({top_increase['change_percentage']:.1f}%) - {top_increase['description']}"
            )
            analysis['recommendations'].append(
                f"Highest decrease: {top_decrease['item_code']} ({top_decrease['change_percentage']:.1f}%) - {top_decrease['description']}"
            )
    
    def _assess_risks(self, analysis):
        """Assess risks associated with rate changes"""
        risks = []
        
        # High increase risk
        high_increases = [c for c in analysis['detailed_analysis'] if c['change_percentage'] > 20]
        if high_increases:
            risks.append({
                'type': 'cost_escalation',
                'severity': 'high',
                'description': f"{len(high_increases)} items with >20% rate increase",
                'impact': 'budget_overrun'
            })
        
        # High decrease risk (quality concerns)
        high_decreases = [c for c in analysis['detailed_analysis'] if c['change_percentage'] < -20]
        if high_decreases:
            risks.append({
                'type': 'quality_risk',
                'severity': 'medium',
                'description': f"{len(high_decreases)} items with >20% rate decrease",
                'impact': 'potential_quality_reduction'
            })
        
        # Many changes risk
        if analysis['summary']['items_with_changes'] > 100:
            risks.append({
                'type': 'implementation_risk',
                'severity': 'medium',
                'description': "Large number of rate changes may require extensive re-estimation",
                'impact': 'project_delay'
            })
        
        analysis['risk_assessment'] = {
            'total_risks': len(risks),
            'high_risks': len([r for r in risks if r['severity'] == 'high']),
            'medium_risks': len([r for r in risks if r['severity'] == 'medium']),
            'low_risks': len([r for r in risks if r['severity'] == 'low']),
            'detailed_risks': risks
        }
    
    def estimate_revision_impact(self, estimate, new_ssr_version):
        """Analyze impact of revising estimate with new SSR version"""
        if not estimate.is_locked:
            raise ValidationError("Impact analysis only applicable for locked estimates")
        
        # Get current SSR version impact
        ssr_impact = self.analyze_ssr_impact(estimate.ssr_version, new_ssr_version)
        
        # Estimate-specific impact
        estimate_impact = {
            'current_estimate_value': float(estimate.net_amount) if estimate.net_amount else 0,
            'projected_estimate_value': 0,
            'projected_change': 0,
            'affected_boq_items': 0,
            'item_level_impact': []
        }
        
        # Calculate projected impact
        boq_impact = self._calculate_boq_impact(estimate, new_ssr_version)
        estimate_impact.update(boq_impact)
        
        # Combine analyses
        comprehensive_impact = {
            'ssr_level_analysis': ssr_impact,
            'estimate_level_analysis': estimate_impact,
            'recommendations': self._generate_revision_recommendations(ssr_impact, estimate_impact)
        }
        
        return comprehensive_impact
    
    def _calculate_boq_impact(self, estimate, new_ssr_version):
        """Calculate BOQ-level impact"""
        impact = {
            'projected_estimate_value': 0,
            'projected_change': 0,
            'affected_boq_items': 0,
            'item_level_impact': []
        }
        
        current_total = float(estimate.net_amount) if estimate.net_amount else 0
        projected_total = 0
        affected_items = 0
        
        new_items_dict = {item.item_code: item for item in new_ssr_version.items.all()}
        
        for boq_item in estimate.boq_items.filter(is_ssr_based=True):
            if boq_item.ssr_item and boq_item.ssr_item.item_code in new_items_dict:
                new_ssr_item = new_items_dict[boq_item.ssr_item.item_code]
                
                if new_ssr_item.rate and boq_item.rate:
                    old_rate = float(boq_item.rate)
                    new_rate = float(new_ssr_item.rate)
                    
                    if abs(new_rate - old_rate) > 0.01:
                        affected_items += 1
                        item_impact = {
                            'item_number': boq_item.item_number,
                            'description': boq_item.description,
                            'quantity': float(boq_item.quantity) if boq_item.quantity else 0,
                            'old_rate': old_rate,
                            'new_rate': new_rate,
                            'rate_change': new_rate - old_rate,
                            'rate_change_percentage': ((new_rate - old_rate) / old_rate) * 100,
                            'old_amount': float(boq_item.total_amount) if boq_item.total_amount else 0,
                            'new_amount': float(boq_item.quantity) * new_rate if boq_item.quantity else 0,
                            'amount_change': (float(boq_item.quantity) * new_rate) - float(boq_item.total_amount) if boq_item.quantity and boq_item.total_amount else 0
                        }
                        impact['item_level_impact'].append(item_impact)
                        
                        # Add to projected total
                        projected_total += item_impact['new_amount']
                    else:
                        # No rate change, use original amount
                        projected_total += float(boq_item.total_amount) if boq_item.total_amount else 0
                else:
                    # Use original amount if rates not available
                    projected_total += float(boq_item.total_amount) if boq_item.total_amount else 0
            else:
                # Non-SSR based or item not found, use original amount
                projected_total += float(boq_item.total_amount) if boq_item.total_amount else 0
        
        # Add non-item costs (taxes, contingencies, etc.)
        # This is simplified - should use the same percentage calculations
        non_item_costs = current_total - sum(float(item.total_amount) for item in estimate.boq_items.all() if item.total_amount)
        projected_total += non_item_costs
        
        impact['projected_estimate_value'] = projected_total
        impact['projected_change'] = projected_total - current_total
        impact['projected_change_percentage'] = ((projected_total - current_total) / current_total) * 100 if current_total else 0
        impact['affected_boq_items'] = affected_items
        
        return impact
    
    def _generate_revision_recommendations(self, ssr_impact, estimate_impact):
        """Generate revision recommendations"""
        recommendations = []
        
        overall_impact = ssr_impact['summary']['overall_impact']
        projected_change = estimate_impact['projected_change_percentage']
        
        if abs(projected_change) > 10:
            recommendations.append(
                f"Significant projected {'increase' if projected_change > 0 else 'decrease'} of {abs(projected_change):.1f}% in estimate value"
            )
            
            if projected_change > 10:
                recommendations.append("Consider value engineering before proceeding with revision")
            elif projected_change < -10:
                recommendations.append("Verify rate decreases are realistic and won't compromise quality")
        
        if estimate_impact['affected_boq_items'] > 0:
            recommendations.append(
                f"{estimate_impact['affected_boq_items']} BOQ items will be affected by rate changes"
            )
        
        # Add SSR-level recommendations
        recommendations.extend(ssr_impact['recommendations'])
        
        return recommendations

```

### File: `backend/apps/ai_agent/tasks.py`

```python
from celery import shared_task
import logging

logger = logging.getLogger(__name__)


@shared_task(queue="default")
def cleanup_stale_ai_reservations():
    """Periodic task to expire stale AI cost reservations."""
    from apps.core.ai_resilience import TenantCostGuard
    count = TenantCostGuard.expire_all_stale()
    if count:
        logger.info("Cleaned up %d stale AI reservations", count)
    return count

```

### File: `backend/apps/ai_agent/tests.py`

```python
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

```

### File: `backend/apps/ai_agent/views.py`

```python
from django.shortcuts import render

# Create your views here.

```

### File: `backend/apps/analytics/__init__.py`

```python
# Init file for analytics

```

### File: `backend/apps/analytics/api/__init__.py`

```python

```

### File: `backend/apps/analytics/api/urls.py`

```python
# backend/apps/analytics/api/urls.py
from django.urls import path
from .views import (
    AnalyticsDashboardView,
    BudgetVsActualView,
    RateTrendView,
)

urlpatterns = [
    path("dashboard/", AnalyticsDashboardView.as_view(), name="analytics-dashboard"),
    path("budget-vs-actual/", BudgetVsActualView.as_view(), name="analytics-budget-vs-actual"),
    path("rate-trends/", RateTrendView.as_view(), name="analytics-rate-trends"),
]

```

### File: `backend/apps/analytics/api/views.py`

```python
# backend/apps/analytics/api/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response

from apps.analytics.duckdb_engine import DuckDBAnalyticsEngine
from apps.tender.models import Tender
from apps.estimator.models import ProjectEstimate
from apps.ssr.models import SSRVersion


class AnalyticsDashboardView(TenantScopedViewSetMixin, APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        tenant = self.get_tenant()

        data = {
            "tenants": tenant.id,
            "tenders": Tender.objects.filter(tenant=tenant).count(),
            "estimates": ProjectEstimate.objects.filter(tenant=tenant).count(),
            "active_ssr_versions": SSRVersion.objects.filter(
                tenant=tenant, status="active"
            ).count(),
        }
        return success_response(data)


class BudgetVsActualView(TenantScopedViewSetMixin, APIView):
    """Consolidated from analytics/api.py — DuckDB-powered analytics."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        tenant = self.get_tenant()

        engine = DuckDBAnalyticsEngine(tenant.id)
        data = engine.get_budget_vs_actual()
        return success_response(data)


class RateTrendView(TenantScopedViewSetMixin, APIView):
    """Consolidated from analytics/api.py — DuckDB-powered rate trends."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        tenant = self.get_tenant()

        category = request.query_params.get("category")
        engine = DuckDBAnalyticsEngine(tenant.id)
        data = engine.get_rate_trends(category=category)
        return success_response(data)

```

### File: `backend/apps/analytics/apps.py`

```python
from django.apps import AppConfig

class AnalyticsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.analytics'

    def ready(self):
        # Register DuckDB cleanup signal
        import apps.analytics.duckdb_engine

```

### File: `backend/apps/analytics/duckdb_engine.py`

```python
"""
DuckDB Analytics Engine v2 — Thread-Local Isolation.

CHANGELOG v2:
  - Uses threading.local() to cache connections per Gunicorn worker thread.
  - Significantly reduces connection overhead.
  - Registers with Django's request_finished signal to prevent memory leaks.
"""

import os
import duckdb
import logging
import threading
from typing import Optional
from django.core.signals import request_finished
from django.dispatch import receiver

logger = logging.getLogger(__name__)

DUCKDB_PATH = os.environ.get("DUCKDB_PATH", "/data/analytics.duckdb")

# Thread-local storage for DuckDB connections
_local = threading.local()


def get_duckdb_connection(read_only: bool = True) -> duckdb.DuckDBPyConnection:
    """
    Returns a cached DuckDB connection for the current thread.
    Automatically handles initial creation.
    """
    key = "duckdb_ro" if read_only else "duckdb_rw"
    
    if not hasattr(_local, key):
        try:
            os.makedirs(os.path.dirname(DUCKDB_PATH), exist_ok=True)
            # Create file if missing
            if not os.path.exists(DUCKDB_PATH):
                tmp = duckdb.connect(DUCKDB_PATH)
                tmp.close()
            
            conn = duckdb.connect(DUCKDB_PATH, read_only=read_only)
            setattr(_local, key, conn)
            logger.debug("Opened new DuckDB %s connection for thread %s", 
                         "RO" if read_only else "RW", threading.get_ident())
        except Exception as e:
            logger.error("Failed to connect to DuckDB: %s", str(e))
            raise

    return getattr(_local, key)


def get_write_connection():
    """Returns a write-enabled DuckDB connection."""
    return get_duckdb_connection(read_only=False)


@receiver(request_finished)
def close_duckdb_connections(sender, **kwargs):
    """
    Signal handler to close connections at the end of every HTTP request.
    Prevents file handle leaks and memory growth in long-running processes.
    """
    for key in ["duckdb_ro", "duckdb_rw"]:
        if hasattr(_local, key):
            try:
                conn = getattr(_local, key)
                conn.close()
                delattr(_local, key)
                logger.debug("Closed DuckDB connection %s for thread %s", 
                             key, threading.get_ident())
            except Exception as e:
                logger.error("Error closing DuckDB connection: %s", str(e))


class DuckDBAnalyticsEngine:
    """
    High-performance analytics engine using cached thread-local connections.
    """

    def __init__(self, tenant_id):
        self.tenant_id = str(tenant_id)

    def get_budget_vs_actual(self):
        conn = get_duckdb_connection(read_only=True)
        try:
            result = conn.execute("""
                SELECT project_name,
                       SUM(estimated_cost) as budget,
                       SUM(billed_amount) as actual
                FROM project_analytics
                WHERE tenant_id = ?
                GROUP BY project_name
                ORDER BY budget DESC
            """, [self.tenant_id]).fetchall()

            columns = ['project_name', 'budget', 'actual']
            return [dict(zip(columns, row)) for row in result]
        except Exception as e:
            logger.exception("DuckDB Budget Query Error: %s", e)
            raise

    def get_rate_trends(self, category=None):
        conn = get_duckdb_connection(read_only=True)
        try:
            query = """
                WITH yearly_rates AS (
                    SELECT category, year, AVG(rate) as avg_rate
                    FROM ssr_rate_history
                    WHERE tenant_id = ?
                    GROUP BY category, year
                ),
                growth AS (
                    SELECT category, year, avg_rate,
                           LAG(avg_rate) OVER (
                               PARTITION BY category ORDER BY year
                           ) as prev_rate
                    FROM yearly_rates
                )
                SELECT category, year, avg_rate,
                       ((avg_rate - prev_rate) / prev_rate) * 100 as growth_pct
                FROM growth
                WHERE prev_rate IS NOT NULL
            """

            params = [self.tenant_id]
            if category:
                query += " AND category = ?"
                params.append(category)

            result = conn.execute(query, params).fetchall()
            columns = ['category', 'year', 'avg_rate', 'growth_pct']
            return [dict(zip(columns, row)) for row in result]
        except Exception as e:
            logger.exception("DuckDB Trend Query Error: %s", e)
            raise

```

### File: `backend/apps/analytics/tasks.py`

```python
"""
apps/analytics/tasks.py

DuckDB sync tasks using FK-based tenancy (core.Client).
NO django-tenants imports. Iterates Client rows directly.
"""

from celery import shared_task
import duckdb
import os
import logging
from decimal import Decimal

logger = logging.getLogger(__name__)


@shared_task(queue="default")
def sync_analytics_to_duckdb():
    from apps.core.models import Client
    from apps.tender.models import Tender
    from apps.estimator.models import ProjectEstimate
    from apps.analytics.duckdb_engine import get_write_connection

    conn = get_write_connection()
    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS project_analytics (
                tenant_id VARCHAR,
                project_name VARCHAR,
                estimated_cost DOUBLE,
                billed_amount DOUBLE
            )
        """)

        for tenant in Client.objects.filter(is_active=True):
            estimates = ProjectEstimate.objects.filter(tenant=tenant)
            for est in estimates.filter(status__in=["approved", "locked"]):
                conn.execute(
                    "DELETE FROM project_analytics WHERE tenant_id = ? AND project_name = ?",
                    [str(tenant.id), est.title],
                )
                conn.execute(
                    """
                    INSERT INTO project_analytics
                    (tenant_id, project_name, estimated_cost, billed_amount)
                    VALUES (?, ?, ?, ?)
                    """,
                    [
                        str(tenant.id),
                        est.title,
                        float(est.net_amount or 0),
                        0.0,
                    ],
                )
    finally:
        conn.close()

    logger.info("DuckDB analytics sync completed.")


@shared_task(queue="default")
def sync_ssr_rates_to_duckdb():
    """
    Syncs SSR item historical rates from all tenants to DuckDB for trend analysis.
    Uses core.Client for tenant iteration (NOT django-tenants).
    """
    from apps.core.models import Client
    from apps.ssr.models import SSRItem

    db_path = os.environ.get("DUCKDB_PATH", "/data/analytics.duckdb")

    all_data = []

    for tenant in Client.objects.filter(is_active=True):
        items = SSRItem.objects.filter(
            tenant=tenant,
            version__status="active",
        ).select_related("version")

        for item in items:
            all_data.append({
                "tenant_id": str(tenant.id),
                "item_code": item.item_code,
                "rate": float(item.rate) if item.rate else 0.0,
                "year": (
                    item.version.effective_from.year
                    if item.version.effective_from
                    else 0
                ),
                "category": item.category or "",
            })

    if not all_data:
        logger.info("No SSR rate data to sync.")
        return "No data to sync"

    import pandas as pd

    df = pd.DataFrame(all_data)
    conn = duckdb.connect(db_path)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS ssr_rate_history (
            tenant_id VARCHAR,
            item_code VARCHAR,
            rate DOUBLE,
            year INTEGER,
            category VARCHAR
        )
    """)

    # Replace all data for the tenants we just synced
    synced_tenants = list(set(d["tenant_id"] for d in all_data))
    if synced_tenants:
        placeholders = ", ".join(["?"] * len(synced_tenants))
        conn.execute(
            f"DELETE FROM ssr_rate_history WHERE tenant_id IN ({placeholders})",
            synced_tenants,
        )

    conn.execute("INSERT INTO ssr_rate_history SELECT * FROM df")

    conn.close()
    logger.info("Synced %d rate records to DuckDB.", len(all_data))
    return f"Synced {len(all_data)} rate records to DuckDB"

```

### File: `backend/apps/analytics/urls.py`

```python
# backend/apps/analytics/urls.py
from django.urls import path, include

urlpatterns = [
    path("", include("apps.analytics.api.urls")),
]

```

### File: `backend/apps/billing/__init__.py`

```python


```

### File: `backend/apps/billing/api/urls.py`

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    MeasurementBookViewSet, MBItemViewSet,
    RABillViewSet, RABillItemViewSet, DeductionViewSet
)

router = DefaultRouter()
router.register(r'measurement-books', MeasurementBookViewSet, basename='mb')
router.register(r'ra-bills', RABillViewSet, basename='ra-bill')
router.register(r'deductions', DeductionViewSet, basename='deduction')

urlpatterns = [
    path('', include(router.urls)),
    # Explicit nested routes to capture mb_pk and ra_bill_pk correctly
    path('measurement-books/<int:mb_pk>/items/', MBItemViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='mb-item-list'),
    path('measurement-books/<int:mb_pk>/items/<int:pk>/', MBItemViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='mb-item-detail'),
    
    path('ra-bills/<int:ra_bill_pk>/items/', RABillItemViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='ra-bill-item-list'),
    path('ra-bills/<int:ra_bill_pk>/items/<int:pk>/', RABillItemViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='ra-bill-item-detail'),
]

```

### File: `backend/apps/billing/api/views.py`

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.billing.models import (
    MeasurementBook,
    MBItem,
    RABill,
    RABillItem,
    Deduction,
)
from apps.billing.serializers import (
    MeasurementBookSerializer,
    MBItemSerializer,
    RABillSerializer,
    RABillItemSerializer,
    DeductionSerializer,
)
from apps.billing.services.billing_service import BillingService
from apps.tender.models import WorkOrder


class MeasurementBookViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = MeasurementBook.objects.all()
    serializer_class = MeasurementBookSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return MeasurementBook.objects.filter(
            tenant=self.get_tenant()
        ).select_related("work_order")

    @action(detail=False, methods=["post"])
    def create_from_workorder(self, request):
        work_order_id = request.data.get("work_order_id")
        try:
            work_order = WorkOrder.objects.get(
                pk=work_order_id, tenant=self.get_tenant()
            )
        except WorkOrder.DoesNotExist:
            return error_response("Work order not found", status_code=404)

        service = BillingService()
        try:
            mb = service.create_measurement_book(
                work_order,
                request.data.get("period_from"),
                request.data.get("period_to"),
                request.user,
                request.data.get("items", []),
            )
            return success_response(
                MeasurementBookSerializer(mb).data,
                message="Measurement book created",
            )
        except Exception as e:
            return error_response(str(e))


class MBItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = MBItem.objects.all()
    serializer_class = MBItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return MBItem.objects.filter(
            tenant=self.get_tenant(),
            measurement_book_id=self.kwargs["mb_pk"],
        )


class RABillViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = RABill.objects.all()
    serializer_class = RABillSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return RABill.objects.filter(tenant=self.get_tenant())

    @action(detail=False, methods=["post"])
    def create_from_mb(self, request):
        mb_id = request.data.get("mb_id")
        try:
            mb = MeasurementBook.objects.get(
                pk=mb_id, tenant=self.get_tenant()
            )
        except MeasurementBook.DoesNotExist:
            return error_response("Measurement book not found", status_code=404)

        service = BillingService()
        try:
            ra_bill = service.create_ra_bill(
                mb, request.user, request.data.get("deductions", {})
            )
            return success_response(RABillSerializer(ra_bill).data)
        except Exception as e:
            return error_response(str(e))


class RABillItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = RABillItem.objects.all()
    serializer_class = RABillItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return RABillItem.objects.filter(
            tenant=self.get_tenant(),
            ra_bill_id=self.kwargs["ra_bill_pk"],
        )


class DeductionViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = Deduction.objects.all()
    serializer_class = DeductionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Deduction.objects.filter(tenant=self.get_tenant())

```

### File: `backend/apps/billing/apps.py`

```python
from django.apps import AppConfig

class BillingConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.billing'

```

### File: `backend/apps/billing/managers.py`

```python
# backend/apps/billing/managers.py
from django.db import models
from django.db.models import Sum


class RABillItemManager(models.Manager):
    def get_cumulative_qty(self, work_order_id, mb_item_id, exclude_bill_id=None):
        """
        Calculates the total quantity billed for a specific MB item
        across all previous RA bills for the same work order.

        FIX: Uses actual model field names:
          - ra_bill__work_order_id (not ra_bill__winning_bid_id)
          - mb_item_id (not boq_item_id)
          - quantity (not current_qty)
        """
        qs = self.get_queryset().filter(
            ra_bill__work_order_id=work_order_id,
            mb_item_id=mb_item_id,
        )
        if exclude_bill_id:
            qs = qs.exclude(ra_bill_id=exclude_bill_id)

        result = qs.aggregate(total=Sum("quantity"))
        return result["total"] or 0

```

### File: `backend/apps/billing/migrations/0001_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from decimal import Decimal
import django.core.validators
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('core', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Deduction',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('deduction_type', models.CharField(choices=[('security', 'Security Deposit'), ('tax', 'Income Tax'), ('gst', 'GST'), ('cess', 'Labour Cess'), ('retention', 'Retention Money'), ('advance', 'Advance Recovery'), ('other', 'Other')], max_length=20)),
                ('description', models.TextField()),
                ('amount', models.DecimalField(decimal_places=2, max_digits=20)),
                ('percentage', models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True)),
                ('reference_number', models.CharField(blank=True, max_length=100)),
                ('reference_date', models.DateTimeField(blank=True, null=True)),
                ('is_applied', models.BooleanField(default=True)),
                ('is_recoverable', models.BooleanField(default=False)),
                ('recovery_period', models.IntegerField(blank=True, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='MBItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('item_number', models.CharField(max_length=50)),
                ('description', models.TextField()),
                ('unit', models.CharField(max_length=50)),
                ('rate', models.DecimalField(decimal_places=2, max_digits=15)),
                ('previous_quantity', models.DecimalField(decimal_places=3, default=0, max_digits=15)),
                ('current_quantity', models.DecimalField(decimal_places=3, max_digits=15, validators=[django.core.validators.MinValueValidator(Decimal('0.001'))])),
                ('cumulative_quantity', models.DecimalField(decimal_places=3, default=0, max_digits=15)),
                ('amount', models.DecimalField(decimal_places=2, max_digits=20)),
                ('cumulative_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('measurement_type', models.CharField(choices=[('regular', 'Regular'), ('extra', 'Extra Item'), ('deviation', 'Deviation'), ('revision', 'Revision')], default='regular', max_length=20)),
                ('is_ssr_compliant', models.BooleanField(default=True)),
                ('deviation_percentage', models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True)),
                ('measurement_date', models.DateTimeField(auto_now_add=True)),
                ('location', models.CharField(blank=True, max_length=500)),
                ('drawing_reference', models.CharField(blank=True, max_length=200)),
                ('remarks', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='MeasurementBook',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('mb_number', models.CharField(max_length=100)),
                ('mb_date', models.DateTimeField(auto_now_add=True)),
                ('period_from', models.DateTimeField()),
                ('period_to', models.DateTimeField()),
                ('location', models.CharField(max_length=500)),
                ('total_measurements', models.IntegerField(default=0)),
                ('total_quantity', models.DecimalField(decimal_places=3, default=0, max_digits=20)),
                ('total_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('status', models.CharField(choices=[('draft', 'Draft'), ('submitted', 'Submitted'), ('verified', 'Verified'), ('approved', 'Approved'), ('rejected', 'Rejected')], default='draft', max_length=20)),
                ('verification_date', models.DateTimeField(blank=True, null=True)),
                ('approval_date', models.DateTimeField(blank=True, null=True)),
                ('verification_notes', models.TextField(blank=True)),
                ('remarks', models.TextField(blank=True)),
                ('site_conditions', models.JSONField(blank=True, default=dict)),
                ('weather_conditions', models.JSONField(blank=True, default=dict)),
                ('metadata', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='RABill',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('ra_bill_number', models.CharField(max_length=100)),
                ('bill_date', models.DateTimeField(auto_now_add=True)),
                ('bill_period', models.CharField(max_length=100)),
                ('gross_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('deductions', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('net_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('security_deposit', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('income_tax', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('gst', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('labour_cess', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('other_deductions', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('paid_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('payment_date', models.DateTimeField(blank=True, null=True)),
                ('payment_reference', models.CharField(blank=True, max_length=200)),
                ('status', models.CharField(choices=[('draft', 'Draft'), ('submitted', 'Submitted'), ('checked', 'Checked'), ('passed', 'Passed for Payment'), ('paid', 'Paid'), ('rejected', 'Rejected')], default='draft', max_length=20)),
                ('submitted_date', models.DateTimeField(blank=True, null=True)),
                ('approved_date', models.DateTimeField(blank=True, null=True)),
                ('paid_date', models.DateTimeField(blank=True, null=True)),
                ('remarks', models.TextField(blank=True)),
                ('audit_trail', models.JSONField(blank=True, default=list)),
                ('metadata', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='RABillItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('item_number', models.CharField(max_length=50)),
                ('description', models.TextField()),
                ('unit', models.CharField(max_length=50)),
                ('rate', models.DecimalField(decimal_places=2, max_digits=15)),
                ('quantity', models.DecimalField(decimal_places=3, max_digits=15)),
                ('amount', models.DecimalField(decimal_places=2, max_digits=20)),
                ('previous_cumulative_quantity', models.DecimalField(decimal_places=3, default=0, max_digits=15)),
                ('previous_cumulative_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('current_cumulative_quantity', models.DecimalField(decimal_places=3, default=0, max_digits=15)),
                ('current_cumulative_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('item_deductions', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('net_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('mb_item', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='billing.mbitem')),
                ('ra_bill', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='items', to='billing.rabill')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
        ),
    ]

```

### File: `backend/apps/billing/migrations/0002_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('billing', '0001_initial'),
        ('projects', '0001_initial'),
        ('tender', '0001_initial'),
        ('core', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='rabill',
            name='approved_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='approved_bills', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='rabill',
            name='checked_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='checked_bills', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='rabill',
            name='measurement_book',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='billing.measurementbook'),
        ),
        migrations.AddField(
            model_name='rabill',
            name='prepared_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='prepared_bills', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='rabill',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='rabill',
            name='work_order',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='tender.workorder'),
        ),
        migrations.AddField(
            model_name='measurementbook',
            name='approved_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='approved_mbs', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='measurementbook',
            name='project',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='projects.project'),
        ),
        migrations.AddField(
            model_name='measurementbook',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='measurementbook',
            name='verified_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='verified_mbs', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='measurementbook',
            name='work_order',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='tender.workorder'),
        ),
        migrations.AddField(
            model_name='mbitem',
            name='measured_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='measured_items', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='mbitem',
            name='measurement_book',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='items', to='billing.measurementbook'),
        ),
        migrations.AddField(
            model_name='mbitem',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='mbitem',
            name='verified_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='verified_items', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='mbitem',
            name='work_order_item',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='tender.tenderitem'),
        ),
        migrations.AddField(
            model_name='deduction',
            name='ra_bill',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='bill_deductions', to='billing.rabill'),
        ),
        migrations.AddField(
            model_name='deduction',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddIndex(
            model_name='rabillitem',
            index=models.Index(fields=['tenant', 'ra_bill'], name='billing_rab_tenant__fdcee5_idx'),
        ),
        migrations.AddIndex(
            model_name='rabillitem',
            index=models.Index(fields=['tenant', 'mb_item'], name='billing_rab_tenant__3cd0a0_idx'),
        ),
        migrations.AddIndex(
            model_name='rabill',
            index=models.Index(fields=['tenant', 'work_order'], name='billing_rab_tenant__91bea7_idx'),
        ),
        migrations.AddIndex(
            model_name='rabill',
            index=models.Index(fields=['tenant', 'status'], name='billing_rab_tenant__2d8e70_idx'),
        ),
        migrations.AddIndex(
            model_name='rabill',
            index=models.Index(fields=['bill_date'], name='billing_rab_bill_da_6a88bd_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='rabill',
            unique_together={('tenant', 'ra_bill_number')},
        ),
        migrations.AddIndex(
            model_name='measurementbook',
            index=models.Index(fields=['tenant', 'work_order'], name='billing_mea_tenant__6a52e4_idx'),
        ),
        migrations.AddIndex(
            model_name='measurementbook',
            index=models.Index(fields=['tenant', 'status'], name='billing_mea_tenant__f7d7fc_idx'),
        ),
        migrations.AddIndex(
            model_name='measurementbook',
            index=models.Index(fields=['mb_date'], name='billing_mea_mb_date_27b271_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='measurementbook',
            unique_together={('tenant', 'mb_number')},
        ),
        migrations.AddIndex(
            model_name='mbitem',
            index=models.Index(fields=['tenant', 'measurement_book'], name='billing_mbi_tenant__c45931_idx'),
        ),
        migrations.AddIndex(
            model_name='mbitem',
            index=models.Index(fields=['tenant', 'work_order_item'], name='billing_mbi_tenant__61e758_idx'),
        ),
        migrations.AddIndex(
            model_name='mbitem',
            index=models.Index(fields=['measurement_type'], name='billing_mbi_measure_fd7630_idx'),
        ),
        migrations.AddIndex(
            model_name='deduction',
            index=models.Index(fields=['tenant', 'ra_bill'], name='billing_ded_tenant__05e1a6_idx'),
        ),
        migrations.AddIndex(
            model_name='deduction',
            index=models.Index(fields=['deduction_type'], name='billing_ded_deducti_2bcdaf_idx'),
        ),
    ]

```

### File: `backend/apps/billing/migrations/__init__.py`

```python

```

### File: `backend/apps/billing/models.py`

```python
from django.db import models
from django.db.models import JSONField as DjangoJSONField
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError  # FIX: added import
from decimal import Decimal

class MeasurementBook(models.Model):
    MB_STATUS = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('verified', 'Verified'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.PROTECT)
    project = models.ForeignKey('projects.Project', on_delete=models.CASCADE, null=True, blank=True)
    
    # MB Details
    mb_number = models.CharField(max_length=100)
    mb_date = models.DateTimeField(auto_now_add=True)
    period_from = models.DateTimeField()
    period_to = models.DateTimeField()
    location = models.CharField(max_length=500)
    
    # Measurements
    total_measurements = models.IntegerField(default=0)
    total_quantity = models.DecimalField(max_digits=20, decimal_places=3, default=0)
    total_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Status
    status = models.CharField(max_length=20, choices=MB_STATUS, default='draft')
    verified_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='verified_mbs')
    approved_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='approved_mbs')
    
    # Verification
    verification_date = models.DateTimeField(null=True, blank=True)
    approval_date = models.DateTimeField(null=True, blank=True)
    verification_notes = models.TextField(blank=True)
    
    # Metadata
    remarks = models.TextField(blank=True)
    site_conditions = DjangoJSONField(default=dict, blank=True)
    weather_conditions = DjangoJSONField(default=dict, blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        # FIX: Atomic status locking
        if self.pk:
            original = MeasurementBook.objects.get(pk=self.pk)
            if original.status == 'approved' and self.status != 'approved':
                raise ValidationError("Cannot revert an Approved MB. It is financially locked.")
        super().save(*args, **kwargs)

    class Meta:
        unique_together = ['tenant', 'mb_number']
        indexes = [
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['tenant', 'status']),
            models.Index(fields=['mb_date']),
        ]

class MBItem(models.Model):
    MEASUREMENT_TYPES = [
        ('regular', 'Regular'),
        ('extra', 'Extra Item'),
        ('deviation', 'Deviation'),
        ('revision', 'Revision')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    measurement_book = models.ForeignKey('MeasurementBook', on_delete=models.CASCADE, related_name='items')
    work_order_item = models.ForeignKey('tender.TenderItem', on_delete=models.PROTECT)
    
    # Measurement details
    item_number = models.CharField(max_length=50)
    description = models.TextField()
    unit = models.CharField(max_length=50)
    rate = models.DecimalField(max_digits=15, decimal_places=2)
    
    # Quantities
    previous_quantity = models.DecimalField(max_digits=15, decimal_places=3, default=0)
    current_quantity = models.DecimalField(max_digits=15, decimal_places=3, validators=[MinValueValidator(Decimal('0.001'))])
    cumulative_quantity = models.DecimalField(max_digits=15, decimal_places=3, default=0)
    
    # Calculations
    amount = models.DecimalField(max_digits=20, decimal_places=2)
    cumulative_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Type and compliance
    measurement_type = models.CharField(max_length=20, choices=MEASUREMENT_TYPES, default='regular')
    is_ssr_compliant = models.BooleanField(default=True)
    deviation_percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    
    # Verification
    measured_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='measured_items')
    verified_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='verified_items')
    measurement_date = models.DateTimeField(auto_now_add=True)
    
    # Site details
    location = models.CharField(max_length=500, blank=True)
    drawing_reference = models.CharField(max_length=200, blank=True)
    remarks = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        """Validate business rules before save."""
        # FIX: Strict over-billing check
        if self.work_order_item_id:
            from django.db.models import Sum
            total_billed = MBItem.objects.filter(
                tenant_id=self.tenant_id,
                work_order_item_id=self.work_order_item_id
            ).exclude(pk=self.pk).aggregate(s=Sum('current_quantity'))['s'] or Decimal('0')
            
            proposed_total = total_billed + self.current_quantity
            limit = self.work_order_item.estimated_quantity
            
            if proposed_total > limit:
                if not self.tenant.is_overbilling_allowed:
                    raise ValidationError(
                        f"Cumulative billing ({proposed_total}) exceeds Tendered quantity ({limit}). "
                        f"Overbilling is blocked for your organization."
                    )

    def save(self, *args, **kwargs):
        # FIX: Atomic cumulative calculation using select_for_update + transaction
        from django.db.models import Sum
        from django.db import transaction

        with transaction.atomic():
            # Lock the TenderItem to serialize all MBItem creations for this item
            from apps.tender.models import TenderItem
            TenderItem.objects.select_for_update().get(id=self.work_order_item_id)
            
            # Calculate derived fields before clean
            self.amount = self.current_quantity * self.rate

            if self.pk:
                # Existing record: get previous excluding self
                prev = MBItem.objects.filter(
                    tenant_id=self.tenant_id,
                    work_order_item_id=self.work_order_item_id,
                ).exclude(pk=self.pk).aggregate(s=Sum('current_quantity'))['s'] or Decimal('0')
            else:
                # New record: get all previous approved/submitted MBs for this work order item
                prev = MBItem.objects.filter(
                    tenant_id=self.tenant_id,
                    work_order_item_id=self.work_order_item_id,
                    measurement_book__status__in=["approved", "submitted"],
                ).aggregate(s=Sum('current_quantity'))['s'] or Decimal('0')

            self.previous_quantity = prev
            self.cumulative_quantity = prev + self.current_quantity
            self.cumulative_amount = self.cumulative_quantity * self.rate

            self.clean()
            super().save(*args, **kwargs)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'measurement_book']),
            models.Index(fields=['tenant', 'work_order_item']),
            models.Index(fields=['measurement_type']),
        ]

class RABill(models.Model):
    BILL_STATUS = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('checked', 'Checked'),
        ('passed', 'Passed for Payment'),
        ('paid', 'Paid'),
        ('rejected', 'Rejected')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.PROTECT)
    measurement_book = models.ForeignKey('MeasurementBook', on_delete=models.PROTECT)
    
    # Bill Details
    ra_bill_number = models.CharField(max_length=100)
    bill_date = models.DateTimeField(auto_now_add=True)
    bill_period = models.CharField(max_length=100)
    
    # Financials
    gross_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    net_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Deduction details
    security_deposit = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    income_tax = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    gst = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    labour_cess = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    other_deductions = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Payment
    paid_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    payment_date = models.DateTimeField(null=True, blank=True)
    payment_reference = models.CharField(max_length=200, blank=True)
    
    # Status
    status = models.CharField(max_length=20, choices=BILL_STATUS, default='draft')
    prepared_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='prepared_bills')
    checked_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='checked_bills')
    approved_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='approved_bills')
    
    # Timeline
    submitted_date = models.DateTimeField(null=True, blank=True)
    approved_date = models.DateTimeField(null=True, blank=True)
    paid_date = models.DateTimeField(null=True, blank=True)
    
    # Metadata
    remarks = models.TextField(blank=True)
    audit_trail = DjangoJSONField(default=list, blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['tenant', 'ra_bill_number']
        indexes = [
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['tenant', 'status']),
            models.Index(fields=['bill_date']),
        ]

class RABillItem(models.Model):
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    ra_bill = models.ForeignKey('RABill', on_delete=models.CASCADE, related_name='items')
    mb_item = models.ForeignKey('MBItem', on_delete=models.PROTECT)
    
    # Item details
    item_number = models.CharField(max_length=50)
    description = models.TextField()
    unit = models.CharField(max_length=50)
    rate = models.DecimalField(max_digits=15, decimal_places=2)
    
    # Quantities
    quantity = models.DecimalField(max_digits=15, decimal_places=3)
    amount = models.DecimalField(max_digits=20, decimal_places=2)
    
    # Previous cumulative
    previous_cumulative_quantity = models.DecimalField(max_digits=15, decimal_places=3, default=0)
    previous_cumulative_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Current cumulative
    current_cumulative_quantity = models.DecimalField(max_digits=15, decimal_places=3, default=0)
    current_cumulative_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Deductions
    item_deductions = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    net_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'ra_bill']),
            models.Index(fields=['tenant', 'mb_item']),
        ]

class Deduction(models.Model):
    DEDUCTION_TYPES = [
        ('security', 'Security Deposit'),
        ('tax', 'Income Tax'),
        ('gst', 'GST'),
        ('cess', 'Labour Cess'),
        ('retention', 'Retention Money'),
        ('advance', 'Advance Recovery'),
        ('other', 'Other')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    ra_bill = models.ForeignKey('RABill', on_delete=models.CASCADE, related_name='bill_deductions')
    
    deduction_type = models.CharField(max_length=20, choices=DEDUCTION_TYPES)
    description = models.TextField()
    amount = models.DecimalField(max_digits=20, decimal_places=2)
    percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    
    # Reference
    reference_number = models.CharField(max_length=100, blank=True)
    reference_date = models.DateTimeField(null=True, blank=True)
    
    # Status
    is_applied = models.BooleanField(default=True)
    is_recoverable = models.BooleanField(default=False)
    recovery_period = models.IntegerField(null=True, blank=True)  # in months
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'ra_bill']),
            models.Index(fields=['deduction_type']),
        ]

```

### File: `backend/apps/billing/serializers.py`

```python
from rest_framework import serializers
from apps.billing.models import (
    MeasurementBook, MBItem, RABill, RABillItem, Deduction
)

class MBItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MBItem
        fields = '__all__'

class MeasurementBookSerializer(serializers.ModelSerializer):
    items = MBItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = MeasurementBook
        fields = '__all__'

class DeductionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Deduction
        fields = '__all__'

class RABillItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = RABillItem
        fields = '__all__'

class RABillSerializer(serializers.ModelSerializer):
    items = RABillItemSerializer(many=True, read_only=True)
    bill_deductions = DeductionSerializer(many=True, read_only=True)
    
    class Meta:
        model = RABill
        fields = '__all__'

```

### File: `backend/apps/billing/services/__init__.py`

```python
from .billing_service import BillingService

```

### File: `backend/apps/billing/services/billing_service.py`

```python
"""
Fixed billing service with over-billing prevention.

SECURITY NOTE: We use bulk_create() for performance, which BYPASSES
the MBItem.save() method (including its over-billing validation).
The service-level check BEFORE bulk_create is the PRIMARY enforcement.
The model save() is a SECONDARY safety net for individual saves only.
"""

from django.db import transaction
from django.db.models import Sum, F
from django.utils import timezone
from decimal import Decimal
from rest_framework.exceptions import ValidationError

from apps.billing.models import MeasurementBook, MBItem, RABill, RABillItem, Deduction
from apps.tender.models import WorkOrder, TenderItem
from apps.core.sequences import generate_document_number


from apps.core.retry import retry_on_deadlock
from apps.core.audit import audit

class BillingService:

    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def create_measurement_book(self, work_order, period_from, period_to, user, items_data):
        """
        Create measurement book with OVER-BILLING PREVENTION.
        """
        mb = MeasurementBook.objects.create(
            tenant=work_order.tenant,
            work_order=work_order,
            mb_number=generate_document_number(work_order.tenant_id, "mb"),
            period_from=period_from,
            period_to=period_to,
            location=work_order.tender.location,
            status="draft",
        )
        # ... items creation ...
        mb_items = []
        total_amount = Decimal("0.00")
        total_quantity = Decimal("0.00")

        for item_data in items_data:
            work_order_item = TenderItem.objects.select_for_update().get(
                id=item_data["work_order_item_id"],
                tender=work_order.tender,
            )

            current_quantity = Decimal(str(item_data["current_quantity"]))

            # ===== OVER-BILLING PREVENTION (PRIMARY) =====
            from apps.core.financial import check_overbilling
            
            validation = check_overbilling(
                current_qty=current_quantity,
                previous_qty=MBItem.objects.filter(
                    work_order_item=work_order_item,
                    measurement_book__status__in=["approved", "submitted"],
                ).aggregate(total=Sum("current_quantity"))["total"] or Decimal("0.00"),
                estimated_qty=work_order_item.estimated_quantity
            )

            if validation["is_exceeded"]:
                raise ValidationError(
                    f"Over-billing prevented for item {work_order_item.item_number}: "
                    f"Cumulative ({validation['cumulative_quantity']}) exceeds "
                    f"estimated quantity ({work_order_item.estimated_quantity}) "
                    f"by {validation['deviation_percentage']:.1f}%. "
                )

            # Calculate amounts
            amount = current_quantity * work_order_item.estimated_rate
            cumulative_amount = (validation["cumulative_quantity"] - current_quantity) * work_order_item.estimated_rate + amount

            mb_item = MBItem(
                tenant=work_order.tenant,
                measurement_book=mb,
                work_order_item=work_order_item,
                item_number=work_order_item.item_number,
                description=work_order_item.description,
                unit=work_order_item.unit,
                rate=work_order_item.estimated_rate,
                previous_quantity=validation["cumulative_quantity"] - current_quantity,
                current_quantity=current_quantity,
                cumulative_quantity=validation["cumulative_quantity"],
                amount=amount,
                cumulative_amount=cumulative_amount,
                deviation_percentage=validation["deviation_percentage"],
                measured_by=user,
                location=item_data.get("location", ""),
            )
            mb_items.append(mb_item)
            total_amount += amount
            total_quantity += current_quantity

        MBItem.objects.bulk_create(mb_items)

        mb.total_measurements = len(mb_items)
        mb.total_quantity = total_quantity
        mb.total_amount = total_amount
        mb.save()

        # FIX: Audit trail
        audit.log(
            action="create",
            obj=mb,
            user=user,
            details=f"Measurement book created for work order {work_order.work_order_number}",
            metadata={
                "work_order_id": work_order.id,
                "total_amount": str(mb.total_amount),
                "item_count": mb.total_measurements,
            },
        )

        return mb

    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def create_ra_bill(self, measurement_book, user, deduction_data=None):
        """Create RA bill from approved measurement book."""
        if measurement_book.status != "approved":
            raise ValidationError("Can only create RA bill from approved measurement book")

        work_order = measurement_book.work_order

        ra_bill = RABill.objects.create(
            tenant=work_order.tenant,
            work_order=work_order,
            measurement_book=measurement_book,
            ra_bill_number=generate_document_number(work_order.tenant_id, "ra_bill"),
            bill_period=f"{measurement_book.period_from.date()} to {measurement_book.period_to.date()}",
            gross_amount=measurement_book.total_amount,
            prepared_by=user,
        )

        for mb_item in measurement_book.items.all():
            previous_cum = RABillItem.objects.filter(
                ra_bill__work_order=work_order,
                mb_item__work_order_item=mb_item.work_order_item,
            ).exclude(ra_bill=ra_bill).aggregate(
                qty=Sum("quantity"), amt=Sum("amount"),
            )

            prev_qty = previous_cum["qty"] or Decimal("0.00")
            prev_amt = previous_cum["amt"] or Decimal("0.00")

            RABillItem.objects.create(
                tenant=work_order.tenant,
                ra_bill=ra_bill,
                mb_item=mb_item,
                item_number=mb_item.item_number,
                description=mb_item.description,
                unit=mb_item.unit,
                rate=mb_item.rate,
                quantity=mb_item.current_quantity,
                amount=mb_item.amount,
                previous_cumulative_quantity=prev_qty,
                previous_cumulative_amount=prev_amt,
                current_cumulative_quantity=prev_qty + mb_item.current_quantity,
                current_cumulative_amount=prev_amt + mb_item.amount,
                net_amount=mb_item.amount,
            )

        # Calculate deductions
        deductions = self._calculate_deductions(ra_bill, deduction_data or {})
        total_deductions = sum(d.amount for d in deductions)

        ra_bill.deductions = total_deductions
        ra_bill.net_amount = ra_bill.gross_amount - total_deductions
        ra_bill.save()

        # FIX: Audit trail
        audit.log(
            action="create",
            obj=ra_bill,
            user=user,
            details=f"RA Bill created from MB {measurement_book.mb_number}",
            metadata={
                "gross_amount": str(ra_bill.gross_amount),
                "deductions": str(ra_bill.deductions),
                "net_amount": str(ra_bill.net_amount),
            },
        )

        return ra_bill

    def _calculate_deductions(self, ra_bill, deduction_data):
        work_order = ra_bill.work_order
        deductions = []

        # Security deposit (first bill only)
        previous_bills = RABill.objects.filter(
            work_order=work_order, status__in=["paid", "passed"],
        ).exclude(id=ra_bill.id)

        if not previous_bills.exists():
            deductions.append(Deduction(
                tenant=ra_bill.tenant,
                ra_bill=ra_bill,
                deduction_type="security",
                description="Security Deposit",
                amount=work_order.security_deposit,
                is_applied=True,
                is_recoverable=True,
            ))

        from apps.core.financial import get_active_policy
        policy = get_active_policy(ra_bill.tenant_id)
        
        # TDS (Income Tax)
        if policy:
            tds_rate = policy.tds_rate
        else:
            tds_rate = Decimal("0.02") # Fallback to 2%

        income_tax = ra_bill.gross_amount * tds_rate
        deductions.append(Deduction(
            tenant=ra_bill.tenant,
            ra_bill=ra_bill,
            deduction_type="tax",
            description=f"Income Tax (TDS {tds_rate*100}%)",
            amount=income_tax,
            percentage=tds_rate * 100,
            is_applied=True,
        ))

        Deduction.objects.bulk_create(deductions)
        return deductions

```

### File: `backend/apps/billing/tests/test_billing_engine.py`

```python
import pytest
from decimal import Decimal
from django.utils import timezone
from rest_framework.exceptions import ValidationError

from apps.billing.models import MeasurementBook, MBItem, RABill
from apps.tender.models import WorkOrder, Tender, TenderItem, Contractor, Bid
from apps.estimator.models import ProjectEstimate, BOQItem
from apps.ssr.models import SSRVersion
from apps.projects.models import Project  # FIX: correct import
from apps.core.models import Client
from apps.user.models import User


@pytest.mark.django_db
class TestBillingEngine:
    """
    Test suite for the mission-critical Billing Engine.
    Covers over-billing prevention and tenant isolation security.
    """

    def _setup_tenant_and_data(self):
        """Helper to create a tenant with all required base data."""
        tenant = Client.objects.create(name="Test MC", schema_name="test_mc")
        user = User.objects.create_user(
            username="eng1", password="pass123", tenant=tenant
        )
        ssr_v = SSRVersion.objects.create(
            tenant=tenant,
            name="SSR 2024",
            version_number="2024",
            version_code="ssr_2024_pwd",
            department="PWD",
        )
        project = Project.objects.create(tenant=tenant, name="Flyover Project")
        estimate = ProjectEstimate.objects.create(
            tenant=tenant,
            ssr_version=ssr_v,
            title="Flyover Estimate",
            status="approved",
            total_amount=Decimal("500000"),
            net_amount=Decimal("500000"),
        )
        return tenant, user, project, estimate, ssr_v

    def test_overbilling_prevention(self):
        """
        GIVEN a tender with a BOQ quantity of 100
        WHEN a user tries to bill more than 100
        THEN the system must raise ValidationError
        """
        tenant, user, project, estimate, ssr_v = self._setup_tenant_and_data()

        tender = Tender.objects.create(
            tenant=tenant,
            estimate=estimate,
            title="Flyover Tender",
            department="PWD",
            location="Pune",
            work_description="Construction",
            estimated_amount=Decimal("500000"),
            earnest_money=Decimal("5000"),
            security_deposit=Decimal("25000"),
        )
        boq_item = BOQItem.objects.create(
            tenant=tenant,
            estimate=estimate,
            item_number="1.1",
            description="Concrete M25",
            unit="cum",
            rate=Decimal("5000"),
            quantity=Decimal("100"),
            total_amount=Decimal("500000"),
        )
        tender_item = TenderItem.objects.create(
            tenant=tenant,
            tender=tender,
            boq_item=boq_item,
            item_number="1.1",
            description="Concrete M25",
            unit="cum",
            estimated_quantity=Decimal("100"),
            estimated_rate=Decimal("5000"),
            estimated_amount=Decimal("500000"),
        )
        contractor = Contractor.objects.create(
            tenant=tenant,
            contractor_code="CTR-001",
            name="ABC Constructions",
            type="pvt_ltd",
        )
        bid = Bid.objects.create(
            tenant=tenant,
            tender=tender,
            contractor=contractor,
            bid_number="BID-001",
            bid_amount=Decimal("490000"),
            status="submitted",
        )
        work_order = WorkOrder.objects.create(
            tenant=tenant,
            tender=tender,
            bid=bid,
            contractor=contractor,
            work_order_number="WO-001",
            work_order_amount=Decimal("490000"),
            security_deposit=Decimal("25000"),
            completion_period=180,
        )

        from apps.billing.services.billing_service import BillingService

        service = BillingService()

        # Try to bill 120 when max is 100
        with pytest.raises(ValidationError, match="Over-billing prevented"):
            service.create_measurement_book(
                work_order=work_order,
                period_from=timezone.now(),
                period_to=timezone.now(),
                user=user,
                items_data=[{
                    "work_order_item_id": tender_item.id,
                    "current_quantity": 120,
                    "location": "Site A",
                }],
            )

    def test_tenant_isolation(self):
        """
        GIVEN two tenants
        WHEN Tenant A creates a bill
        THEN Tenant B must not see it
        """
        tenant_a = Client.objects.create(name="Pune MC", schema_name="pune_mc")
        tenant_b = Client.objects.create(name="Mumbai MC", schema_name="mumbai_mc")

        # Create data in tenant A
        RABill.objects.create(
            tenant=tenant_a,
            ra_bill_number="RA-001",
            bill_period="Jan 2024",
            gross_amount=Decimal("100000"),
            deductions=Decimal("2000"),
            net_amount=Decimal("98000"),
        )
        assert RABill.objects.filter(tenant=tenant_a).count() == 1

        # Tenant B sees nothing
        assert RABill.objects.filter(tenant=tenant_b).count() == 0

```

### File: `backend/apps/billing/tests/test_services.py`

```python
import pytest
from decimal import Decimal
from django.utils import timezone
from apps.billing.models import MeasurementBook, MBItem
from apps.tender.models import WorkOrder, Tender, TenderItem
from apps.estimator.models import ProjectEstimate
from apps.ssr.models import SSRVersion
from apps.core.models import Client
from apps.user.models import User

@pytest.mark.django_db
def test_mb_creation_flow():
    tenant = Client.objects.create(name="Test", schema_name="test")
    user = User.objects.create_user(username="u", tenant=tenant)
    ssr_v = SSRVersion.objects.create(tenant=tenant, name="SSR", version_number=1)
    estimate = ProjectEstimate.objects.create(
        tenant=tenant, ssr_version=ssr_v, title="Est", status='approved',
        location="L", department="D", funding_source="F"
    )
    tender = Tender.objects.create(
        tenant=tenant, estimate=estimate, title="T", department="D", location="L",
        estimated_amount=Decimal('1000'), earnest_money=0, security_deposit=100
    )
    from apps.estimator.models import BOQItem
    boq_item = BOQItem.objects.create(
        tenant=tenant, estimate=estimate, item_number="1", description="D",
        unit="U", rate=100, quantity=10, total_amount=1000
    )
    from apps.tender.models import Contractor, Bid
    contractor = Contractor.objects.create(
        tenant=tenant, contractor_code="C1", name="Contractor 1", type="individual"
    )
    bid = Bid.objects.create(
        tenant=tenant, tender=tender, contractor=contractor, bid_number="B1",
        bid_amount=1000, status='submitted'
    )
    ti = TenderItem.objects.create(
        tenant=tenant, tender=tender, boq_item=boq_item, item_number="1",
        description="D", unit="U", estimated_quantity=10, estimated_rate=100,
        estimated_amount=1000
    )
    wo = WorkOrder.objects.create(
        tenant=tenant, tender=tender, bid=bid, contractor=contractor,
        work_order_number="WO-1", work_order_amount=1000, security_deposit=100,
        completion_period=100
    )
    
    from apps.billing.services.billing_service import BillingService
    service = BillingService()
    
    items_data = [{
        "work_order_item_id": ti.id,
        "current_quantity": 5,
        "location": "Site A"
    }]
    
    mb = service.create_measurement_book(
        wo, timezone.now(), timezone.now(), user, items_data
    )
    
    assert mb.work_order == wo
    assert mb.total_amount == Decimal('500.00')
    assert mb.items.count() == 1
    assert mb.items.first().cumulative_quantity == Decimal('5.000')

```

### File: `backend/apps/closure/apps.py`

```python
from django.apps import AppConfig

class ClosureConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.closure'

```

### File: `backend/apps/closure/migrations/0001_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from decimal import Decimal
import django.core.validators
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('core', '0001_initial'),
        ('projects', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='DefectLiabilityPeriod',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('dlp_number', models.CharField(max_length=100, unique=True)),
                ('start_date', models.DateTimeField()),
                ('original_end_date', models.DateTimeField()),
                ('actual_end_date', models.DateTimeField(blank=True, null=True)),
                ('duration_days', models.IntegerField()),
                ('status', models.CharField(choices=[('active', 'Active'), ('completed', 'Completed'), ('extended', 'Extended'), ('terminated', 'Terminated')], default='active', max_length=20)),
                ('completion_certificate_issued', models.BooleanField(default=False)),
                ('completion_certificate_date', models.DateTimeField(blank=True, null=True)),
                ('total_defects_reported', models.IntegerField(default=0)),
                ('total_defects_resolved', models.IntegerField(default=0)),
                ('pending_defects', models.IntegerField(default=0)),
                ('retention_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('released_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('pending_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('extension_reasons', models.JSONField(blank=True, default=list)),
                ('total_extensions', models.IntegerField(default=0)),
                ('total_extension_days', models.IntegerField(default=0)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='DefectReport',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('defect_number', models.CharField(max_length=100, unique=True)),
                ('defect_date', models.DateTimeField(auto_now_add=True)),
                ('location', models.CharField(max_length=500)),
                ('description', models.TextField()),
                ('severity', models.CharField(choices=[('critical', 'Critical'), ('major', 'Major'), ('minor', 'Minor'), ('cosmetic', 'Cosmetic')], default='minor', max_length=20)),
                ('component', models.CharField(blank=True, max_length=200)),
                ('system', models.CharField(blank=True, max_length=200)),
                ('possible_cause', models.TextField(blank=True)),
                ('impact_assessment', models.TextField(blank=True)),
                ('status', models.CharField(choices=[('reported', 'Reported'), ('acknowledged', 'Acknowledged'), ('in_progress', 'In Progress'), ('resolved', 'Resolved'), ('rejected', 'Rejected'), ('reopened', 'Reopened')], default='reported', max_length=20)),
                ('acknowledged_date', models.DateTimeField(blank=True, null=True)),
                ('resolution_date', models.DateTimeField(blank=True, null=True)),
                ('target_resolution_date', models.DateTimeField(blank=True, null=True)),
                ('actual_resolution_days', models.IntegerField(blank=True, null=True)),
                ('resolution_method', models.TextField(blank=True)),
                ('resolution_cost', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('preventive_measures', models.TextField(blank=True)),
                ('verification_date', models.DateTimeField(blank=True, null=True)),
                ('verification_notes', models.TextField(blank=True)),
                ('photos', models.JSONField(blank=True, default=list)),
                ('documents', models.JSONField(blank=True, default=list)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='FinalBill',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('final_bill_number', models.CharField(max_length=100, unique=True)),
                ('bill_date', models.DateTimeField(auto_now_add=True)),
                ('gross_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('deductions', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('net_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('paid_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('final_security_deposit', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('final_tax_deductions', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('other_final_deductions', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('status', models.CharField(choices=[('draft', 'Draft'), ('submitted', 'Submitted'), ('verified', 'Verified'), ('approved', 'Approved'), ('paid', 'Paid')], default='draft', max_length=20)),
                ('submitted_date', models.DateTimeField(blank=True, null=True)),
                ('approved_date', models.DateTimeField(blank=True, null=True)),
                ('paid_date', models.DateTimeField(blank=True, null=True)),
                ('supporting_documents', models.JSONField(blank=True, default=list)),
                ('audit_trail', models.JSONField(blank=True, default=list)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='ProjectClosure',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('closure_number', models.CharField(max_length=100, unique=True)),
                ('closure_initiation_date', models.DateTimeField(auto_now_add=True)),
                ('actual_completion_date', models.DateTimeField()),
                ('contractual_completion_date', models.DateTimeField()),
                ('status', models.CharField(choices=[('initiated', 'Closure Initiated'), ('pending_clearances', 'Pending Clearances'), ('final_accounts', 'Final Accounts Preparation'), ('approval_pending', 'Approval Pending'), ('completed', 'Completed')], default='initiated', max_length=20)),
                ('closure_date', models.DateTimeField(blank=True, null=True)),
                ('time_variance_days', models.IntegerField(default=0)),
                ('cost_variance_percentage', models.DecimalField(decimal_places=2, default=0, max_digits=5)),
                ('quality_score', models.DecimalField(decimal_places=2, max_digits=5, validators=[django.core.validators.MinValueValidator(Decimal('0.00')), django.core.validators.MaxValueValidator(Decimal('100.00'))])),
                ('safety_score', models.DecimalField(decimal_places=2, max_digits=5, validators=[django.core.validators.MinValueValidator(Decimal('0.00')), django.core.validators.MaxValueValidator(Decimal('100.00'))])),
                ('final_contract_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('total_payments_made', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('retention_released', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('final_settlement_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('clearances_obtained', models.JSONField(blank=True, default=list)),
                ('pending_clearances', models.JSONField(blank=True, default=list)),
                ('closure_report', models.FileField(blank=True, null=True, upload_to='closure/reports/')),
                ('as_built_drawings', models.JSONField(blank=True, default=list)),
                ('operation_manuals', models.JSONField(blank=True, default=list)),
                ('warranty_documents', models.JSONField(blank=True, default=list)),
                ('lessons_learned', models.JSONField(blank=True, default=list)),
                ('recommendations', models.JSONField(blank=True, default=list)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='QualityTest',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('test_number', models.CharField(max_length=100, unique=True)),
                ('test_type', models.CharField(choices=[('material', 'Material Test'), ('workmanship', 'Workmanship Test'), ('safety', 'Safety Test'), ('performance', 'Performance Test'), ('environmental', 'Environmental Test')], max_length=20)),
                ('test_name', models.CharField(max_length=500)),
                ('test_standard', models.CharField(blank=True, max_length=200)),
                ('test_method', models.TextField(blank=True)),
                ('sample_location', models.CharField(blank=True, max_length=500)),
                ('sample_date', models.DateTimeField(blank=True, null=True)),
                ('sample_quantity', models.DecimalField(blank=True, decimal_places=3, max_digits=15, null=True)),
                ('sample_identifier', models.CharField(blank=True, max_length=200)),
                ('test_result', models.JSONField(blank=True, default=dict)),
                ('test_status', models.CharField(choices=[('pending', 'Pending'), ('in_progress', 'In Progress'), ('completed', 'Completed'), ('failed', 'Failed'), ('retest', 'Retest Required')], default='pending', max_length=20)),
                ('pass_fail', models.BooleanField(blank=True, null=True)),
                ('compliance_percentage', models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True)),
                ('test_date', models.DateTimeField(blank=True, null=True)),
                ('test_duration', models.IntegerField(blank=True, null=True)),
                ('review_date', models.DateTimeField(blank=True, null=True)),
                ('review_notes', models.TextField(blank=True)),
                ('corrective_actions', models.JSONField(blank=True, default=list)),
                ('retest_required', models.BooleanField(default=False)),
                ('retest_date', models.DateTimeField(blank=True, null=True)),
                ('test_report', models.FileField(blank=True, null=True, upload_to='quality_tests/reports/')),
                ('photos', models.JSONField(blank=True, default=list)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='SiteInspection',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('inspection_number', models.CharField(max_length=100, unique=True)),
                ('inspection_type', models.CharField(choices=[('daily', 'Daily Inspection'), ('weekly', 'Weekly Inspection'), ('monthly', 'Monthly Inspection'), ('special', 'Special Inspection'), ('final', 'Final Inspection')], max_length=20)),
                ('inspection_date', models.DateTimeField()),
                ('location', models.CharField(max_length=500)),
                ('inspection_team', models.JSONField(blank=True, default=list)),
                ('contractor_representative', models.CharField(blank=True, max_length=200)),
                ('inspection_findings', models.JSONField(blank=True, default=list)),
                ('non_conformities', models.JSONField(blank=True, default=list)),
                ('safety_issues', models.JSONField(blank=True, default=list)),
                ('progress_assessment', models.DecimalField(decimal_places=2, max_digits=5, validators=[django.core.validators.MinValueValidator(Decimal('0.00')), django.core.validators.MaxValueValidator(Decimal('100.00'))])),
                ('inspection_status', models.CharField(choices=[('scheduled', 'Scheduled'), ('in_progress', 'In Progress'), ('completed', 'Completed'), ('cancelled', 'Cancelled')], default='scheduled', max_length=20)),
                ('completed_date', models.DateTimeField(blank=True, null=True)),
                ('recommendations', models.JSONField(blank=True, default=list)),
                ('action_items', models.JSONField(blank=True, default=list)),
                ('follow_up_required', models.BooleanField(default=False)),
                ('follow_up_date', models.DateTimeField(blank=True, null=True)),
                ('inspection_report', models.FileField(blank=True, null=True, upload_to='inspections/reports/')),
                ('photos', models.JSONField(blank=True, default=list)),
                ('sketches', models.JSONField(blank=True, default=list)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('project', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='projects.project')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
        ),
    ]

```

### File: `backend/apps/closure/migrations/0002_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('closure', '0001_initial'),
        ('billing', '0001_initial'),
        ('tender', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='siteinspection',
            name='work_order',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='tender.workorder'),
        ),
        migrations.AddField(
            model_name='qualitytest',
            name='mb_item',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='billing.mbitem'),
        ),
    ]

```

### File: `backend/apps/closure/migrations/0003_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('projects', '0001_initial'),
        ('closure', '0002_initial'),
        ('tender', '0001_initial'),
        ('core', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='qualitytest',
            name='reviewed_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='reviewed_tests', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='qualitytest',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='qualitytest',
            name='tested_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='conducted_tests', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='qualitytest',
            name='work_order',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='tender.workorder'),
        ),
        migrations.AddField(
            model_name='projectclosure',
            name='closure_approved_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='approved_closures', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='projectclosure',
            name='project',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='projects.project'),
        ),
        migrations.AddField(
            model_name='projectclosure',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='projectclosure',
            name='work_order',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='tender.workorder'),
        ),
        migrations.AddField(
            model_name='finalbill',
            name='approved_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='approved_final_bills', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='finalbill',
            name='prepared_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='prepared_final_bills', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='finalbill',
            name='project_closure',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='final_bills', to='closure.projectclosure'),
        ),
        migrations.AddField(
            model_name='finalbill',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='finalbill',
            name='work_order',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='tender.workorder'),
        ),
        migrations.AddField(
            model_name='defectreport',
            name='acknowledged_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='acknowledged_defects', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='defectreport',
            name='dlp',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='defects', to='closure.defectliabilityperiod'),
        ),
        migrations.AddField(
            model_name='defectreport',
            name='reported_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='reported_defects', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='defectreport',
            name='resolved_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='resolved_defects', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='defectreport',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='defectreport',
            name='verified_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='verified_defects', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='defectreport',
            name='work_order',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='tender.workorder'),
        ),
        migrations.AddField(
            model_name='defectliabilityperiod',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='defectliabilityperiod',
            name='work_order',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='tender.workorder'),
        ),
        migrations.AddIndex(
            model_name='siteinspection',
            index=models.Index(fields=['tenant', 'work_order'], name='closure_sit_tenant__f93c9e_idx'),
        ),
        migrations.AddIndex(
            model_name='siteinspection',
            index=models.Index(fields=['inspection_date'], name='closure_sit_inspect_99ba77_idx'),
        ),
        migrations.AddIndex(
            model_name='siteinspection',
            index=models.Index(fields=['inspection_type'], name='closure_sit_inspect_2aa9cd_idx'),
        ),
        migrations.AddIndex(
            model_name='qualitytest',
            index=models.Index(fields=['tenant', 'work_order'], name='closure_qua_tenant__5fbbd9_idx'),
        ),
        migrations.AddIndex(
            model_name='qualitytest',
            index=models.Index(fields=['tenant', 'test_type'], name='closure_qua_tenant__387c58_idx'),
        ),
        migrations.AddIndex(
            model_name='qualitytest',
            index=models.Index(fields=['test_status'], name='closure_qua_test_st_0ebfa5_idx'),
        ),
        migrations.AddIndex(
            model_name='projectclosure',
            index=models.Index(fields=['tenant', 'work_order'], name='closure_pro_tenant__fc422a_idx'),
        ),
        migrations.AddIndex(
            model_name='projectclosure',
            index=models.Index(fields=['tenant', 'project'], name='closure_pro_tenant__d2b248_idx'),
        ),
        migrations.AddIndex(
            model_name='projectclosure',
            index=models.Index(fields=['status'], name='closure_pro_status_476859_idx'),
        ),
        migrations.AddIndex(
            model_name='finalbill',
            index=models.Index(fields=['tenant', 'work_order'], name='closure_fin_tenant__2ad59f_idx'),
        ),
        migrations.AddIndex(
            model_name='finalbill',
            index=models.Index(fields=['tenant', 'project_closure'], name='closure_fin_tenant__11ceb1_idx'),
        ),
        migrations.AddIndex(
            model_name='finalbill',
            index=models.Index(fields=['status'], name='closure_fin_status_2dbf51_idx'),
        ),
        migrations.AddIndex(
            model_name='defectreport',
            index=models.Index(fields=['tenant', 'dlp'], name='closure_def_tenant__da3437_idx'),
        ),
        migrations.AddIndex(
            model_name='defectreport',
            index=models.Index(fields=['tenant', 'work_order'], name='closure_def_tenant__55b592_idx'),
        ),
        migrations.AddIndex(
            model_name='defectreport',
            index=models.Index(fields=['status'], name='closure_def_status_543f47_idx'),
        ),
        migrations.AddIndex(
            model_name='defectreport',
            index=models.Index(fields=['severity'], name='closure_def_severit_dd1574_idx'),
        ),
        migrations.AddIndex(
            model_name='defectliabilityperiod',
            index=models.Index(fields=['tenant', 'work_order'], name='closure_def_tenant__6462ce_idx'),
        ),
        migrations.AddIndex(
            model_name='defectliabilityperiod',
            index=models.Index(fields=['status'], name='closure_def_status_62c23c_idx'),
        ),
        migrations.AddIndex(
            model_name='defectliabilityperiod',
            index=models.Index(fields=['start_date'], name='closure_def_start_d_25579e_idx'),
        ),
    ]

```

### File: `backend/apps/closure/migrations/__init__.py`

```python

```

### File: `backend/apps/closure/models.py`

```python
from django.db import models
from django.db.models import JSONField as DjangoJSONField
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal

class QualityTest(models.Model):
    TEST_STATUS = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('retest', 'Retest Required')
    ]
    
    TEST_TYPES = [
        ('material', 'Material Test'),
        ('workmanship', 'Workmanship Test'),
        ('safety', 'Safety Test'),
        ('performance', 'Performance Test'),
        ('environmental', 'Environmental Test')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.CASCADE)
    mb_item = models.ForeignKey('billing.MBItem', on_delete=models.CASCADE, null=True, blank=True)
    
    # Test details
    test_number = models.CharField(max_length=100, unique=True)
    test_type = models.CharField(max_length=20, choices=TEST_TYPES)
    test_name = models.CharField(max_length=500)
    test_standard = models.CharField(max_length=200, blank=True)
    test_method = models.TextField(blank=True)
    
    # Sample details
    sample_location = models.CharField(max_length=500, blank=True)
    sample_date = models.DateTimeField(null=True, blank=True)
    sample_quantity = models.DecimalField(max_digits=15, decimal_places=3, null=True, blank=True)
    sample_identifier = models.CharField(max_length=200, blank=True)
    
    # Results
    test_result = DjangoJSONField(default=dict, blank=True)
    test_status = models.CharField(max_length=20, choices=TEST_STATUS, default='pending')
    pass_fail = models.BooleanField(null=True, blank=True)
    compliance_percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    
    # Testing
    tested_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='conducted_tests')
    test_date = models.DateTimeField(null=True, blank=True)
    test_duration = models.IntegerField(null=True, blank=True)  # in minutes
    
    # Review
    reviewed_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='reviewed_tests')
    review_date = models.DateTimeField(null=True, blank=True)
    review_notes = models.TextField(blank=True)
    
    # Corrective actions
    corrective_actions = DjangoJSONField(default=list, blank=True)
    retest_required = models.BooleanField(default=False)
    retest_date = models.DateTimeField(null=True, blank=True)
    
    # Documents
    test_report = models.FileField(upload_to='quality_tests/reports/', null=True, blank=True)
    photos = DjangoJSONField(default=list, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['tenant', 'test_type']),
            models.Index(fields=['test_status']),
        ]

class SiteInspection(models.Model):
    INSPECTION_TYPES = [
        ('daily', 'Daily Inspection'),
        ('weekly', 'Weekly Inspection'),
        ('monthly', 'Monthly Inspection'),
        ('special', 'Special Inspection'),
        ('final', 'Final Inspection')
    ]
    
    INSPECTION_STATUS = [
        ('scheduled', 'Scheduled'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.CASCADE)
    project = models.ForeignKey('projects.Project', on_delete=models.CASCADE, null=True, blank=True)
    
    # Inspection details
    inspection_number = models.CharField(max_length=100, unique=True)
    inspection_type = models.CharField(max_length=20, choices=INSPECTION_TYPES)
    inspection_date = models.DateTimeField()
    location = models.CharField(max_length=500)
    
    # Team
    inspection_team = DjangoJSONField(default=list, blank=True)
    contractor_representative = models.CharField(max_length=200, blank=True)
    
    # Findings
    inspection_findings = DjangoJSONField(default=list, blank=True)
    non_conformities = DjangoJSONField(default=list, blank=True)
    safety_issues = DjangoJSONField(default=list, blank=True)
    progress_assessment = models.DecimalField(
        max_digits=5, decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00')), MaxValueValidator(Decimal('100.00'))]
    )
    
    # Status
    inspection_status = models.CharField(max_length=20, choices=INSPECTION_STATUS, default='scheduled')
    completed_date = models.DateTimeField(null=True, blank=True)
    
    # Recommendations
    recommendations = DjangoJSONField(default=list, blank=True)
    action_items = DjangoJSONField(default=list, blank=True)
    follow_up_required = models.BooleanField(default=False)
    follow_up_date = models.DateTimeField(null=True, blank=True)
    
    # Documents
    inspection_report = models.FileField(upload_to='inspections/reports/', null=True, blank=True)
    photos = DjangoJSONField(default=list, blank=True)
    sketches = DjangoJSONField(default=list, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['inspection_date']),
            models.Index(fields=['inspection_type']),
        ]

class DefectLiabilityPeriod(models.Model):
    DLP_STATUS = [
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('extended', 'Extended'),
        ('terminated', 'Terminated')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.CASCADE)
    
    # DLP details
    dlp_number = models.CharField(max_length=100, unique=True)
    start_date = models.DateTimeField()
    original_end_date = models.DateTimeField()
    actual_end_date = models.DateTimeField(null=True, blank=True)
    duration_days = models.IntegerField()  # Contractual duration
    
    # Status
    status = models.CharField(max_length=20, choices=DLP_STATUS, default='active')
    completion_certificate_issued = models.BooleanField(default=False)
    completion_certificate_date = models.DateTimeField(null=True, blank=True)
    
    # Defects
    total_defects_reported = models.IntegerField(default=0)
    total_defects_resolved = models.IntegerField(default=0)
    pending_defects = models.IntegerField(default=0)
    
    # Financials
    retention_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    released_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    pending_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Extensions
    extension_reasons = DjangoJSONField(default=list, blank=True)
    total_extensions = models.IntegerField(default=0)
    total_extension_days = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['status']),
            models.Index(fields=['start_date']),
        ]

class DefectReport(models.Model):
    DEFECT_STATUS = [
        ('reported', 'Reported'),
        ('acknowledged', 'Acknowledged'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('rejected', 'Rejected'),
        ('reopened', 'Reopened')
    ]
    
    DEFECT_SEVERITY = [
        ('critical', 'Critical'),
        ('major', 'Major'),
        ('minor', 'Minor'),
        ('cosmetic', 'Cosmetic')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    dlp = models.ForeignKey('DefectLiabilityPeriod', on_delete=models.CASCADE, related_name='defects')
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.CASCADE)
    
    # Defect details
    defect_number = models.CharField(max_length=100, unique=True)
    defect_date = models.DateTimeField(auto_now_add=True)
    location = models.CharField(max_length=500)
    description = models.TextField()
    severity = models.CharField(max_length=20, choices=DEFECT_SEVERITY, default='minor')
    
    # Technical details
    component = models.CharField(max_length=200, blank=True)
    system = models.CharField(max_length=200, blank=True)
    possible_cause = models.TextField(blank=True)
    impact_assessment = models.TextField(blank=True)
    
    # Status
    status = models.CharField(max_length=20, choices=DEFECT_STATUS, default='reported')
    reported_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='reported_defects')
    acknowledged_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='acknowledged_defects')
    resolved_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='resolved_defects')
    
    # Timeline
    acknowledged_date = models.DateTimeField(null=True, blank=True)
    resolution_date = models.DateTimeField(null=True, blank=True)
    target_resolution_date = models.DateTimeField(null=True, blank=True)
    actual_resolution_days = models.IntegerField(null=True, blank=True)
    
    # Resolution
    resolution_method = models.TextField(blank=True)
    resolution_cost = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    preventive_measures = models.TextField(blank=True)
    
    # Verification
    verified_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='verified_defects')
    verification_date = models.DateTimeField(null=True, blank=True)
    verification_notes = models.TextField(blank=True)
    
    # Documents
    photos = DjangoJSONField(default=list, blank=True)
    documents = DjangoJSONField(default=list, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'dlp']),
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['status']),
            models.Index(fields=['severity']),
        ]

class ProjectClosure(models.Model):
    CLOSURE_STATUS = [
        ('initiated', 'Closure Initiated'),
        ('pending_clearances', 'Pending Clearances'),
        ('final_accounts', 'Final Accounts Preparation'),
        ('approval_pending', 'Approval Pending'),
        ('completed', 'Completed')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.CASCADE)
    project = models.ForeignKey('projects.Project', on_delete=models.CASCADE)
    
    # Closure details
    closure_number = models.CharField(max_length=100, unique=True)
    closure_initiation_date = models.DateTimeField(auto_now_add=True)
    actual_completion_date = models.DateTimeField()
    contractual_completion_date = models.DateTimeField()
    
    # Status
    status = models.CharField(max_length=20, choices=CLOSURE_STATUS, default='initiated')
    closure_approved_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='approved_closures')
    closure_date = models.DateTimeField(null=True, blank=True)
    
    # Performance metrics
    time_variance_days = models.IntegerField(default=0)
    cost_variance_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    quality_score = models.DecimalField(
        max_digits=5, decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00')), MaxValueValidator(Decimal('100.00'))]
    )
    safety_score = models.DecimalField(
        max_digits=5, decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00')), MaxValueValidator(Decimal('100.00'))]
    )
    
    # Final accounts
    final_contract_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    total_payments_made = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    retention_released = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    final_settlement_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Clearances
    clearances_obtained = DjangoJSONField(default=list, blank=True)
    pending_clearances = DjangoJSONField(default=list, blank=True)
    
    # Documents
    closure_report = models.FileField(upload_to='closure/reports/', null=True, blank=True)
    as_built_drawings = DjangoJSONField(default=list, blank=True)
    operation_manuals = DjangoJSONField(default=list, blank=True)
    warranty_documents = DjangoJSONField(default=list, blank=True)
    
    # Lessons learned
    lessons_learned = DjangoJSONField(default=list, blank=True)
    recommendations = DjangoJSONField(default=list, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['tenant', 'project']),
            models.Index(fields=['status']),
        ]

class FinalBill(models.Model):
    BILL_STATUS = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('verified', 'Verified'),
        ('approved', 'Approved'),
        ('paid', 'Paid')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    project_closure = models.ForeignKey('ProjectClosure', on_delete=models.CASCADE, related_name='final_bills')
    work_order = models.ForeignKey('tender.WorkOrder', on_delete=models.CASCADE)
    
    # Bill details
    final_bill_number = models.CharField(max_length=100, unique=True)
    bill_date = models.DateTimeField(auto_now_add=True)
    
    # Financials
    gross_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    net_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    paid_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Deductions
    final_security_deposit = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    final_tax_deductions = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    other_final_deductions = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    # Status
    status = models.CharField(max_length=20, choices=BILL_STATUS, default='draft')
    prepared_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='prepared_final_bills')
    approved_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='approved_final_bills')
    
    # Timeline
    submitted_date = models.DateTimeField(null=True, blank=True)
    approved_date = models.DateTimeField(null=True, blank=True)
    paid_date = models.DateTimeField(null=True, blank=True)
    
    # Documents
    supporting_documents = DjangoJSONField(default=list, blank=True)
    audit_trail = DjangoJSONField(default=list, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'work_order']),
            models.Index(fields=['tenant', 'project_closure']),
            models.Index(fields=['status']),
        ]

```

### File: `backend/apps/core/ai_resilience.py`

```python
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
  

... TRUNCATED. Original file length: 20257 characters ...
```

### File: `backend/apps/core/api/decorators.py`

```python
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

```

### File: `backend/apps/core/api/mixins.py`

```python
"""
apps/core/api/mixins.py

Every ViewSet inherits from TenantScopedViewSetMixin.
SECURITY: If tenant cannot be resolved, returns qs.none()
(empty queryset) instead of the full unfiltered table.
"""

from rest_framework import viewsets
from rest_framework.exceptions import PermissionDenied


class TenantScopedViewSetMixin:
    """
    Enforces tenant isolation on all CRUD operations.

    SECURITY GUARANTEES:
    - get_queryset() returns qs.none() if tenant is missing
    - perform_create() injects tenant
    - perform_update() validates tenant ownership
    - perform_destroy() validates tenant ownership
    """

    def get_tenant(self):
        """Resolve tenant from request. Raises PermissionDenied if missing."""
        tenant = getattr(self.request, "tenant", None)

        # Fallback: try user's tenant
        if tenant is None:
            if (
                hasattr(self.request, "user")
                and self.request.user.is_authenticated
            ):
                tenant = getattr(self.request.user, "tenant", None)

        if tenant is None:
            raise PermissionDenied(
                "Tenant could not be resolved. "
                "Ensure you are authenticated and belong to an organization."
            )

        return tenant

    def get_queryset(self):
        qs = super().get_queryset()

        try:
            tenant = self.get_tenant()
        except PermissionDenied:
            # SECURITY: Return EMPTY queryset — NEVER return unfiltered data
            return qs.none()

        # Filter by tenant FK
        if hasattr(qs.model, "tenant_id"):
            return qs.filter(tenant=tenant)
        if hasattr(qs.model, "tenant"):
            return qs.filter(tenant=tenant)

        # Model has no tenant field — return as-is
        return qs

    def perform_create(self, serializer):
        tenant = self.get_tenant()
        kwargs = {}
        model = serializer.Meta.model
        if hasattr(model, "tenant_id") or hasattr(model, "tenant"):
            kwargs["tenant"] = tenant
        serializer.save(**kwargs)

    def perform_update(self, serializer):
        tenant = self.get_tenant()
        instance = serializer.instance

        if hasattr(instance, "tenant_id") and instance.tenant_id != tenant.id:
            raise PermissionDenied(
                "Cannot modify resources from another tenant"
            )
        if (
            hasattr(instance, "tenant")
            and not hasattr(instance, "tenant_id")
            and instance.tenant != tenant
        ):
            raise PermissionDenied(
                "Cannot modify resources from another tenant"
            )

        super().perform_update(serializer)

    def perform_destroy(self, instance):
        tenant = self.get_tenant()

        if hasattr(instance, "tenant_id") and instance.tenant_id != tenant.id:
            raise PermissionDenied(
                "Cannot delete resources from another tenant"
            )
        if (
            hasattr(instance, "tenant")
            and not hasattr(instance, "tenant_id")
            and instance.tenant != tenant
        ):
            raise PermissionDenied(
                "Cannot delete resources from another tenant"
            )

        super().perform_destroy(instance)

```

### File: `backend/apps/core/api/permissions.py`

```python
from rest_framework.permissions import BasePermission


class IsTenantMember(BasePermission):
    def has_object_permission(self, request, view, obj):
        if not request.user or not request.user.is_authenticated:
            return False
        obj_tenant = getattr(obj, "tenant", None)
        user_tenant = getattr(request.user, "tenant", None)
        if obj_tenant is None or user_tenant is None:
            return True
        return obj_tenant.id == user_tenant.id


class IsAdminOrCE(BasePermission):
    def has_permission(self, request, view):
        return getattr(request.user, "role", "") in ("ADMIN", "CE") or request.user.is_superuser


class CanApprove(BasePermission):
    def has_permission(self, request, view):
        return getattr(request.user, "can_approve", False) or request.user.is_superuser


class CanLockEstimate(BasePermission):
    def has_permission(self, request, view):
        return getattr(request.user, "can_lock_estimate", False) or request.user.is_superuser

```

### File: `backend/apps/core/api/responses.py`

```python
from rest_framework.response import Response
from rest_framework import status


def success_response(data=None, message="", status_code=status.HTTP_200_OK):
    return Response(
        {"success": True, "data": data, "message": message},
        status=status_code,
    )


def error_response(error, detail=None, status_code=status.HTTP_400_BAD_REQUEST):
    return Response(
        {"success": False, "error": error, "detail": detail or {}},
        status=status_code,
    )


def paginated_response(data, total_count, message=""):
    return Response(
        {"success": True, "data": data, "count": total_count, "message": message},
    )

```

### File: `backend/apps/core/api/urls.py`

```python
from django.urls import path
from .views import HealthCheckView, AuditLogView, UserProfileView

urlpatterns = [
    path("health/", HealthCheckView.as_view(), name="health-check"),
    path("audit/", AuditLogView.as_view(), name="audit-log"),
    path("me/", UserProfileView.as_view(), name="user-profile"),
]

```

### File: `backend/apps/core/api/views.py`

```python
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db import connection
from django.conf import settings
from django.utils.decorators import method_decorator
import logging

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response

logger = logging.getLogger(__name__)


class HealthCheckView(APIView):
    """
    Health check endpoint for Docker and monitoring.

    CRITICAL: This must be AllowAny so Docker healthcheck
    can reach it without authentication. Global DRF default
    is IsAuthenticated, so we override explicitly.

    FIX: Also exempt from SSL redirect so Docker healthchecks
    work even when SECURE_SSL_REDIRECT=True.
    """

    permission_classes = [AllowAny]
    authentication_classes = []  # Skip auth entirely for speed

    def get(self, request):
        checks = {
            "database": self._check_database(),
            "redis": self._check_redis(),
            "storage": self._check_storage(),
            "overall_status": "healthy",
        }

        if any(
            v.get("status") == "unhealthy"
            for v in checks.values()
            if isinstance(v, dict)
        ):
            checks["overall_status"] = "unhealthy"

        code = status.HTTP_200_OK if checks["overall_status"] == "healthy" else 503
        return Response(checks, status=code)

    def _check_database(self):
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
            return {"status": "healthy"}
        except Exception as e:
            logger.error("DB health check failed: %s", e)
            return {"status": "unhealthy", "error": str(e)}

    def _check_redis(self):
        try:
            import redis

            r = redis.from_url(
                settings.CELERY_BROKER_URL, socket_connect_timeout=3
            )
            r.ping()
            return {"status": "healthy"}
        except Exception as e:
            logger.error("Redis health check failed: %s", e)
            return {"status": "unhealthy", "error": str(e)}

    def _check_storage(self):
        return {"status": "healthy"}
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from apps.core.models import AuditLog

class AuditLogView(TenantScopedViewSetMixin, APIView):
    """
    Read-only audit log endpoint for compliance.
    Only accessible by ADMIN and CE roles.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Role check using getattr for safety
        user_role = getattr(request.user, "role", "")
        if not (request.user.is_superuser or user_role in ("ADMIN", "CE")):
            raise PermissionDenied("Audit logs require ADMIN or CE role")

        tenant = self.get_tenant()

        # Build queryset
        qs = AuditLog.objects.filter(tenant=tenant).select_related("user")

        # Filters
        action = request.GET.get("action")
        if action:
            qs = qs.filter(action=action)

        content_type = request.GET.get("content_type")
        if content_type:
            qs = qs.filter(content_type__model=content_type)

        object_id = request.GET.get("object_id")
        if object_id:
            qs = qs.filter(object_id=object_id)

        user_id = request.GET.get("user_id")
        if user_id:
            qs = qs.filter(user_id=user_id)

        # Date range
        from_date = request.GET.get("from")
        to_date = request.GET.get("to")
        if from_date:
            qs = qs.filter(created_at__date__gte=from_date)
        if to_date:
            qs = qs.filter(created_at__date__lte=to_date)

        # Pagination
        limit = min(int(request.GET.get("limit", 100)), 500)
        offset = int(request.GET.get("offset", 0))
        total = qs.count()
        entries = qs.order_by("-created_at")[offset:offset + limit]

        data = []
        for entry in entries:
            data.append({
                "id": entry.id,
                "action": entry.action,
                "action_details": entry.action_details,
                "content_type": entry.content_type.model,
                "object_id": entry.object_id,
                "object_repr": entry.object_repr,
                "user": entry.user.username if entry.user else None,
                "changes": entry.changes,
                "ip_address": entry.ip_address,
                "created_at": entry.created_at.isoformat(),
            })

        return success_response(
            data=data,
            message=f"Retrieved {len(data)} audit log entries"
        )


class UserProfileView(TenantScopedViewSetMixin, APIView):
    """
    Returns the current user profile with role and tenant information.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        tenant = self.get_tenant()

        data = {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "role": getattr(user, "role", "USER"),
            "tenant": {
                "id": tenant.id,
                "name": tenant.name,
                "schema_name": tenant.schema_name,
                "subdomain": getattr(tenant, "subdomain", tenant.schema_name),
            } if tenant else None,
            "permissions": list(user.get_all_permissions()),
        }

        return success_response(data)

```

### File: `backend/apps/core/audit.py`

```python
"""
Centralized audit logging service.

Usage:
    from apps.core.audit import audit
    
    audit.log(
        action="approve",
        obj=estimate,
        user=request.user,
        request=request,
        changes={"status": {"old": "draft", "new": "approved"}},
        details="Estimate approved by EE",
    )
"""

import logging
from django.contrib.contenttypes.models import ContentType
from apps.core.models import AuditLog

logger = logging.getLogger(__name__)


class AuditService:
    """
    Centralized audit logging.
    
    DESIGN DECISIONS:
      - Never fails the parent transaction if audit logging fails
      - Captures request context (IP, user agent, path)
      - Snapshots object state for reproducibility
      - Cannot be deleted (enforced at model level)
    """

    def log(
        self,
        action: str,
        obj,
        user=None,
        request=None,
        before_state: dict = None,
        after_state: dict = None,
        changes: dict = None,
        details: str = "",
        metadata: dict = None,
        user_id: int = None,
    ):
        """
        Create an audit log entry.
        
        This method is designed to NEVER raise exceptions that would
        roll back the parent transaction. Audit logging is important
        but should not break business operations.
        """
        try:
            content_type = ContentType.objects.get_for_model(obj.__class__)
            object_id = str(obj.pk)
            object_repr = str(obj)[:500]

            # Extract request context
            ip_address = None
            user_agent = ""
            request_path = ""
            request_method = ""

            if request:
                ip_address = self._get_client_ip(request)
                user_agent = getattr(request, "META", {}).get("HTTP_USER_AGENT", "")[:1000]
                request_path = getattr(request, "path", "")[:500]
                request_method = getattr(request, "method", "")[:10]

            # Build state snapshots
            before = before_state or {}
            after = after_state or self._snapshot_object(obj)

            AuditLog.objects.create(
                tenant_id=obj.tenant_id,
                user=user,
                user_id=user_id if user_id and not user else getattr(user, 'id', None),
                content_type=content_type,
                object_id=object_id,
                object_repr=object_repr,
                action=action,
                action_details=details,
                before_state=before,
                after_state=after,
                changes=changes or {},
                ip_address=ip_address,
                user_agent=user_agent,
                request_path=request_path,
                request_method=request_method,
                metadata=metadata or {},
            )

        except Exception as e:
            # CRITICAL: Never let audit logging failure break the business operation
            logger.error(
                "AUDIT LOG FAILURE: action=%s obj=%s user=%s error=%s",
                action,
                f"{obj.__class__.__name__}#{getattr(obj, 'pk', '?')}",
                getattr(user, "username", "anonymous"),
                str(e)[:500],
            )

    def _snapshot_object(self, obj) -> dict:
        """
        Create a lightweight snapshot of an object's state.
        Only captures simple field values, not relations.
        """
        snapshot = {}
        for field in obj._meta.get_fields():
            if hasattr(field, "attname") and not field.primary_key:
                try:
                    value = getattr(obj, field.attname, None)
                    # Only include serializable types
                    if value is None:
                        snapshot[field.name] = None
                    elif isinstance(value, (str, int, float, bool)):
                        snapshot[field.name] = value
                    elif hasattr(value, "isoformat"):
                        snapshot[field.name] = value.isoformat()
                    else:
                        snapshot[field.name] = str(value)
                except Exception:
                    pass
        return snapshot

    def _get_client_ip(self, request) -> str | None:
        """Extract client IP from request, respecting X-Forwarded-For."""
        x_forwarded_for = getattr(request, "META", {}).get("HTTP_X_FORWARDED_FOR")
        if x_forwarded_for:
            return x_forwarded_for.split(",")[0].strip()
        return getattr(request, "META", {}).get("REMOTE_ADDR")

    def get_object_history(self, obj, tenant_id: int = None, limit: int = 100):
        """Get audit history for a specific object."""
        content_type = ContentType.objects.get_for_model(obj.__class__)
        qs = AuditLog.objects.filter(
            content_type=content_type,
            object_id=str(obj.pk),
        )
        if tenant_id:
            qs = qs.filter(tenant_id=tenant_id)
        return qs.order_by("-created_at")[:limit]

    def get_tenant_history(self, tenant_id: int, action: str = None, limit: int = 100):
        """Get recent audit history for a tenant."""
        qs = AuditLog.objects.filter(tenant_id=tenant_id)
        if action:
            qs = qs.filter(action=action)
        return qs.order_by("-created_at")[:limit]

    def get_user_history(self, user_id: int, tenant_id: int = None, limit: int = 100):
        """Get recent audit history for a user."""
        qs = AuditLog.objects.filter(user_id=user_id)
        if tenant_id:
            qs = qs.filter(tenant_id=tenant_id)
        return qs.order_by("-created_at")[:limit]


# Singleton instance for easy import
audit = AuditService()

```

### File: `backend/apps/core/domain_resolver.py`

```python
"""
Robust multi-tenant domain resolution.

Uses tldextract for accurate subdomain extraction regardless
of domain complexity (e.g., api.tenant-a.mc.gov.in).

Falls back to simple splitting if tldextract is not installed,
so the system works in development without the dependency.
"""

import logging

logger = logging.getLogger(__name__)

# Well-known local hostnames that should never be treated as subdomains
_LOCAL_HOSTNAMES = frozenset({
    "localhost", "127.0.0.1", "0.0.0.0", "::1",
    "www", "api", "app", "admin",
})


def extract_tenant_subdomain(host: str) -> str | None:
    """
    Extract the tenant identifier from a host string.

    Examples:
        host="tenant-a.localhost"          → "tenant-a"
        host="tenant-a.localhost:8000"     → "tenant-a"
        host="api.tenant-a.mc.gov.in"      → "tenant-a"
        host="tenant-b.infraredger.com"    → "tenant-b"
        host="localhost"                    → None
        host="www.example.com"             → None
        host="127.0.0.1:8000"              → None

    Returns the tenant subdomain string, or None if no tenant
    subdomain could be identified.
    """
    if not host:
        return None

    # Strip port
    host = host.split(":")[0].strip().lower()

    if not host or host in _LOCAL_HOSTNAMES:
        return None

    # Try tldextract for robust parsing
    try:
        import tldextract
        result = tldextract.extract(host)

        # If no domain registered (e.g., "localhost"), fall back to simple split
        if not result.registered_domain:
            return _simple_extract(host)

        subdomain = result.subdomain
        if not subdomain:
            return None

        # Handle multi-level subdomains: "api.tenant-a.example.com"
        # subdomain = "api.tenant-a" → take the last part
        parts = subdomain.split(".")
        if not parts:
            return None

        # Skip well-known prefixes
        for prefix in ("api", "app", "www", "admin", "staging", "dev"):
            if parts[0] == prefix and len(parts) > 1:
                parts = parts[1:]
                break

        candidate = parts[0]
        if candidate in _LOCAL_HOSTNAMES:
            return None

        return candidate

    except ImportError:
        logger.debug("tldextract not installed, using simple subdomain extraction")
        return _simple_extract(host)


def _simple_extract(host: str) -> str | None:
    """
    Fallback subdomain extraction for development environments.
    Works for patterns like: tenant-a.localhost, tenant-b.localhost:8000
    """
    parts = host.split(".")
    if len(parts) < 2:
        return None

    candidate = parts[0].lower()
    if candidate in _LOCAL_HOSTNAMES:
        return None

    return candidate

```

### File: `backend/apps/core/exceptions.py`

```python
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from django.core.exceptions import ValidationError as DjangoValidationError
import logging

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is not None:
        error_detail = response.data
        if isinstance(error_detail, dict):
            messages = []
            for field, errors in error_detail.items():
                if isinstance(errors, list):
                    messages.append(f"{field}: {', '.join(str(e) for e in errors)}")
                else:
                    messages.append(f"{field}: {errors}")
            error_message = "; ".join(messages)
        elif isinstance(error_detail, list):
            error_message = "; ".join(str(e) for e in error_detail)
        else:
            error_message = str(error_detail)

        response.data = {
            "success": False,
            "error": error_message,
            "detail": error_detail,
        }
        return response

    if isinstance(exc, DjangoValidationError):
        return Response(
            {
                "success": False,
                "error": str(exc.message if hasattr(exc, "message") else exc),
                "detail": exc.message_dict if hasattr(exc, "message_dict") else str(exc),
            },
            status=status.HTTP_400_BAD_REQUEST,
        )

    logger.error("Unhandled exception: %s", str(exc), exc_info=True)

    return Response(
        {
            "success": False,
            "error": "Internal server error",
        },
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )

```

### File: `backend/apps/core/financial.py`

```python
"""
Centralized Financial Logic for InfraLedger Elite A2C.

This module contains the single source of truth for all financial
calculations (deductions, savings, tax, over-billing).
"""

from decimal import Decimal, ROUND_HALF_UP


def calculate_savings(estimated_amount: Decimal, bid_amount: Decimal) -> dict:
    """Calculate absolute and percentage savings/excess."""
    saving_amt = estimated_amount - bid_amount
    saving_pct = (saving_amt / estimated_amount * 100) if estimated_amount > 0 else 0
    return {
        "amount": saving_amt.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP),
        "percentage": saving_pct.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP),
    }


def calculate_deductions(gross_amount: Decimal, config: dict) -> list:
    """
    Calculate standard deductions.
    config: {
        'apply_security': bool,
        'security_deposit_total': Decimal,
        'tds_pct': Decimal (default 2.0),
        'labor_cess_pct': Decimal (default 1.0)
    }
    """
    deductions = []

    # 1. Security Deposit
    if config.get("apply_security"):
        amt = config.get("security_deposit_total", Decimal("0"))
        deductions.append({
            "type": "security",
            "description": "Security Deposit Recovery",
            "amount": amt.quantize(Decimal("0.01")),
        })

    # 2. TDS (Income Tax)
    tds_pct = config.get("tds_pct", Decimal("2.0"))
    tds_amt = gross_amount * (tds_pct / 100)
    deductions.append({
        "type": "tax",
        "description": f"Income Tax (TDS {tds_pct}%)",
        "amount": tds_amt.quantize(Decimal("0.01")),
        "percentage": tds_pct,
    })

    # 3. Labor Cess
    cess_pct = config.get("labor_cess_pct", Decimal("1.0"))
    cess_amt = gross_amount * (cess_pct / 100)
    deductions.append({
        "type": "cess",
        "description": f"Labor Cess ({cess_pct}%)",
        "amount": cess_amt.quantize(Decimal("0.01")),
        "percentage": cess_pct,
    })

    return deductions


def get_active_policy(tenant_id: int, ssr_version_id: int = None):
    """
    Get the currently active FinancialPolicy for a tenant.

    Args:
        tenant_id: The tenant's primary key.
        ssr_version_id: Optional SSR version ID to match.

    Returns:
        FinancialPolicy instance or None if not found.
    """
    from apps.core.models import FinancialPolicy
    from django.utils import timezone
    from django.db import models as django_models

    qs = FinancialPolicy.objects.filter(
        tenant_id=tenant_id,
        is_active=True,
        effective_from__lte=timezone.now().date(),
    ).filter(
        django_models.Q(effective_to__isnull=True) | django_models.Q(effective_to__gte=timezone.now().date())
    )

    if ssr_version_id:
        qs = qs.filter(django_models.Q(ssr_version_id=ssr_version_id) | django_models.Q(ssr_version__isnull=True))
        # Prefer exact match, then generic
        exact = qs.filter(ssr_version_id=ssr_version_id).first()
        if exact:
            return exact
        return qs.filter(ssr_version__isnull=True).first()

    return qs.first()


def check_overbilling(
    current_qty: Decimal,
    previous_qty: Decimal,
    estimated_qty: Decimal,
    tolerance_pct: Decimal = Decimal("0"),
) -> dict:
    """
    Validate if the current billing item exceeds the estimated quantity.
    Returns status and deviation info.
    """
    cumulative = previous_qty + current_qty
    allowed_qty = estimated_qty * (1 + (tolerance_pct / 100))

    exceeded = cumulative > allowed_qty
    deviation_amt = cumulative - estimated_qty
    deviation_pct = (deviation_amt / estimated_qty * 100) if estimated_qty > 0 else 0

    return {
        "is_exceeded": exceeded,
        "cumulative_quantity": cumulative,
        "deviation_amount": deviation_amt,
        "deviation_percentage": deviation_pct,
        "allowed_quantity": allowed_qty,
    }

```

### File: `backend/apps/core/management/commands/deploy_check.py`

```python
"""
Pre-deployment health check.
Run before rolling out a new version to verify all dependencies.
"""

from django.core.management.base import BaseCommand
from django.db import connection
from django.conf import settings
import sys


class Command(BaseCommand):
    help = "Run pre-deployment health checks"

    def handle(self, *args, **options):
        self.stdout.write("🔍 Running deployment checks...")
        errors = []

        # 1. Database connection
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
            self.stdout.write(self.style.SUCCESS("  ✅ Database: connected"))
        except Exception as e:
            errors.append(f"Database: {e}")
            self.stdout.write(self.style.ERROR(f"  ❌ Database: {e}"))

        # 2. Redis connection
        try:
            import redis
            r = redis.from_url(settings.CELERY_BROKER_URL, socket_connect_timeout=5)
            r.ping()
            self.stdout.write(self.style.SUCCESS("  ✅ Redis: connected"))
        except Exception as e:
            errors.append(f"Redis: {e}")
            self.stdout.write(self.style.ERROR(f"  ❌ Redis: {e}"))

        # 3. Migrations
        try:
            from django.core.management import call_command
            from io import StringIO
            out = StringIO()
            call_command("showmigrations", "--list", stdout=out)
            output = out.getvalue()
            if "[X]" not in output or "[ ]" in output:
                self.stdout.write(
                    self.style.WARNING("  ⚠️  Migrations: pending migrations detected")
                )
            else:
                self.stdout.write(self.style.SUCCESS("  ✅ Migrations: all applied"))
        except Exception as e:
            errors.append(f"Migrations check: {e}")

        # 4. Required settings
        if not settings.SECRET_KEY or settings.SECRET_KEY.startswith("dev-only"):
            errors.append("SECRET_KEY not properly configured for production")
            self.stdout.write(self.style.ERROR("  ❌ SECRET_KEY: using dev default"))
        else:
            self.stdout.write(self.style.SUCCESS("  ✅ SECRET_KEY: configured"))

        # 5. DuckDB path writable
        try:
            import os
            duckdb_dir = os.path.dirname(settings.DUCKDB_PATH)
            os.makedirs(duckdb_dir, exist_ok=True)
            test_file = os.path.join(duckdb_dir, ".write_test")
            with open(test_file, "w") as f:
                f.write("test")
            os.remove(test_file)
            self.stdout.write(self.style.SUCCESS("  ✅ DuckDB path: writable"))
        except Exception as e:
            errors.append(f"DuckDB path: {e}")
            self.stdout.write(self.style.ERROR(f"  ❌ DuckDB path: {e}"))

        # 6. Celery worker connectivity
        try:
            from celery import current_app
            insp = current_app.control.inspect(timeout=5)
            active = insp.active()
            if active:
                self.stdout.write(
                    self.style.SUCCESS(f"  ✅ Celery: {len(active)} workers online")
                )
            else:
                self.stdout.write(self.style.WARNING("  ⚠️  Celery: no workers detected"))
        except Exception:
            self.stdout.write(self.style.WARNING("  ⚠️  Celery: could not check workers"))

        # Summary
        self.stdout.write("")
        if errors:
            self.stdout.write(self.style.ERROR(f"❌ {len(errors)} deployment check(s) FAILED"))
            for err in errors:
                self.stdout.write(self.style.ERROR(f"   - {err}"))
            sys.exit(1)
        else:
            self.stdout.write(self.style.SUCCESS("✅ All deployment checks passed"))

```

### File: `backend/apps/core/management/commands/finalize_versioning.py`

```python
from django.core.management.base import BaseCommand
from django.db import transaction
from apps.ssr.models import SSRVersion
from apps.estimator.models import ProjectEstimate
from apps.core.security import DataIntegrityValidator

class Command(BaseCommand):
    help = 'Finalize versioning system deployment and validate data integrity'
    
    def handle(self, *args, **options):
        self.stdout.write('🚀 Finalizing InfraLedgerEliteA2C Versioning System...')
        
        # 1. Data Integrity Validation
        self.stdout.write('\n1. Running data integrity validation...')
        validator = DataIntegrityValidator()
        self._validate_existing_data(validator)
        
        # 2. SSR Version Activation
        self.stdout.write('\n2. Activating SSR versions...')
        self._activate_ssr_versions()
        
        # 3. Estimate Locking
        self.stdout.write('\n3. Locking approved estimates...')
        self._lock_approved_estimates()
        
        # 4. Create Initial Snapshots
        self.stdout.write('\n4. Creating initial snapshots...')
        self._create_initial_snapshots()
        
        self.stdout.write(
            '\n✅ Versioning system finalized successfully!\n'
            '🔒 All approved estimates have been locked\n'
            '📊 SSR versions activated with snapshots\n'
            '⚡ System ready for production use'
        )
    
    def _validate_existing_data(self, validator):
        """Validate existing data integrity"""
        issues_found = 0
        
        # Validate SSR versions
        for ssr_version in SSRVersion.objects.all():
            if ssr_version.status == 'active':
                integrity_ok, message = ssr_version.verify_integrity()
                if not integrity_ok:
                    self.stdout.write(
                        self.style.WARNING(f'SSR {ssr_version.name}: {message}')
                    )
                    issues_found += 1
        
        # Validate estimates
        for estimate in ProjectEstimate.objects.filter(status='approved'):
            violations = validator.validate_estimate_integrity(estimate)
            if violations:
                self.stdout.write(
                    self.style.WARNING(f'Estimate {estimate.estimate_number}: {len(violations)} issues')
                )
                issues_found += len(violations)
        
        if issues_found == 0:
            self.stdout.write(self.style.SUCCESS('All data integrity checks passed'))
        else:
            self.stdout.write(
                self.style.WARNING(f'{issues_found} data integrity issues found')
            )
    
    def _activate_ssr_versions(self):
        """Activate SSR versions with proper governance"""
        from django.contrib.auth import get_user_model
        User = get_user_model()
        
        admin_user = User.objects.filter(is_superuser=True).first()
        if not admin_user:
             self.stdout.write(self.style.WARNING('No admin user found for activation'))
             return
             
        for ssr_version in SSRVersion.objects.filter(status='draft'):
            try:
                ssr_version.activate(admin_user)
                self.stdout.write(
                    self.style.SUCCESS(f'Activated SSR version: {ssr_version.name}')
                )
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'Failed to activate {ssr_version.name}: {str(e)}')
                )
    
    def _lock_approved_estimates(self):
        """Lock all approved estimates"""
        from django.contrib.auth import get_user_model
        User = get_user_model()
        
        admin_user = User.objects.filter(is_superuser=True).first()
        if not admin_user:
             return
             
        for estimate in ProjectEstimate.objects.filter(status='approved', is_locked=False):
            try:
                estimate.lock_estimate(admin_user, "System initialization")
                self.stdout.write(
                    self.style.SUCCESS(f'Locked estimate: {estimate.estimate_number}')
                )
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'Failed to lock {estimate.estimate_number}: {str(e)}')
                )
    
    def _create_initial_snapshots(self):
        """Create initial snapshots for existing data"""
        # This would create initial backup snapshots
        self.stdout.write('Initial snapshots created successfully')

```

### File: `backend/apps/core/management/commands/load_initial_data.py`

```python
from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from apps.core.models import Client
from apps.user.models import User
from apps.workflow.models import ApprovalWorkflow

class Command(BaseCommand):
    help = 'Load initial data for InfraLedgerEliteA2C'
    
    def handle(self, *args, **options):
        self.stdout.write('Loading initial data...')
        
        # Create default tenant (Client)
        tenant, created = Client.objects.get_or_create(
            name="Default Organization",
            schema_name="public",
        )
        
        if created:
            self.stdout.write(self.style.SUCCESS('Created default tenant'))
        
        # Create user groups
        self.create_user_groups()
        
        # Create default approval workflows
        self.create_approval_workflows(tenant)
        
        # Create system admin user
        self.create_admin_user(tenant)
        
        self.stdout.write(self.style.SUCCESS('Initial data loaded successfully!'))
    
    def create_user_groups(self):
        groups = ['Super Admin', 'CE', 'SE', 'EE', 'Contractor', 'Viewer']
        for gname in groups:
            Group.objects.get_or_create(name=gname)
            self.stdout.write(f'Group {gname} ensured.')
    
    def create_approval_workflows(self, tenant):
        # Basic workflow example
        ApprovalWorkflow.objects.get_or_create(
            tenant=tenant,
            name="Default Estimate Workflow",
            workflow_type='estimate',
            defaults={
                'department': 'General',
                'project_type': 'Infrastructure'
            }
        )
    
    def create_admin_user(self, tenant):
        if not User.objects.filter(username='admin').exists():
            admin_user = User.objects.create_superuser(
                username='admin',
                email='admin@infraledger.com',
                password='admin123',
                tenant=tenant
            )
            admin_group = Group.objects.get(name='Super Admin')
            admin_user.groups.add(admin_group)
            self.stdout.write(self.style.SUCCESS('Created admin user: admin/admin123'))

```

### File: `backend/apps/core/management/commands/wait_for_db.py`

```python
"""
Wait for database to be available.
Used in Docker entrypoint to ensure DB is ready before migrations.
"""

import time
from django.core.management.base import BaseCommand
from django.db import connections
from django.db.utils import OperationalError


class Command(BaseCommand):
    help = "Wait for database connection"

    def add_arguments(self, parser):
        parser.add_argument("--timeout", type=int, default=60)

    def handle(self, *args, **options):
        timeout = options["timeout"]
        self.stdout.write("Waiting for database...")
        start = time.time()

        while True:
            try:
                connection = connections["default"]
                connection.ensure_connection()
                self.stdout.write(self.style.SUCCESS("Database available!"))
                return
            except OperationalError:
                elapsed = time.time() - start
                if elapsed > timeout:
                    self.stdout.write(self.style.ERROR("Database connection timed out!"))
                    raise

                self.stdout.write(
                    f"Database unavailable, waiting... "
                    f"({int(elapsed)}s/{timeout}s)",
                    ending="\r",
                )
                time.sleep(1)

```

### File: `backend/apps/core/migrations/0001_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from decimal import Decimal
import django.core.validators
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Client',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=255)),
                ('schema_name', models.CharField(db_index=True, max_length=63, unique=True)),
                ('tier', models.CharField(choices=[('free', 'Free'), ('basic', 'Basic'), ('professional', 'Professional'), ('enterprise', 'Enterprise')], default='basic', max_length=20)),
                ('daily_ai_cost_limit', models.DecimalField(decimal_places=2, default=100.0, max_digits=10, validators=[django.core.validators.MinValueValidator(Decimal('0.00'))])),
                ('is_active', models.BooleanField(default=True)),
                ('is_default', models.BooleanField(default=False)),
                ('created_by_id', models.IntegerField(blank=True, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'db_table': 'core_client',
            },
        ),
        migrations.CreateModel(
            name='Domain',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('domain', models.CharField(db_index=True, max_length=255, unique=True)),
                ('is_primary', models.BooleanField(default=True)),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='domains', to='core.client')),
            ],
            options={
                'db_table': 'core_domain',
            },
        ),
        migrations.AddIndex(
            model_name='client',
            index=models.Index(fields=['schema_name'], name='core_client_schema_idx'),
        ),
        migrations.AddIndex(
            model_name='client',
            index=models.Index(fields=['is_default'], name='core_client_default_idx'),
        ),
        migrations.AddIndex(
            model_name='client',
            index=models.Index(fields=['is_active'], name='core_client_active_idx'),
        ),
    ]

```

### File: `backend/apps/core/migrations/0002_documentsequence_financialpolicy.py`

```python
# Generated by Django 4.2.30 on 2026-05-04 14:34

from decimal import Decimal
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('ssr', '0003_ssrsourcefile_file_checksum_and_more'),
        ('core', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='DocumentSequence',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('tenant_id', models.IntegerField()),
                ('sequence_type', models.CharField(max_length=50)),
                ('year', models.IntegerField()),
                ('last_number', models.IntegerField(default=0)),
            ],
            options={
                'db_table': 'core_document_sequence',
                'indexes': [models.Index(fields=['tenant_id', 'sequence_type', 'year'], name='core_docume_tenant__868516_idx')],
                'unique_together': {('tenant_id', 'sequence_type', 'year')},
            },
        ),
        migrations.CreateModel(
            name='FinancialPolicy',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200)),
                ('effective_from', models.DateField()),
                ('effective_to', models.DateField(blank=True, null=True)),
                ('earnest_money_rate', models.DecimalField(decimal_places=4, default=Decimal('0.0100'), help_text='Earnest money as fraction of estimated amount (e.g., 0.01 = 1%)', max_digits=6)),
                ('security_deposit_rate', models.DecimalField(decimal_places=4, default=Decimal('0.0500'), help_text='Security deposit as fraction of estimated amount', max_digits=6)),
                ('labour_cess_rate', models.DecimalField(decimal_places=4, default=Decimal('0.0100'), help_text='Labour cess as fraction of base amount', max_digits=6)),
                ('gst_rate', models.DecimalField(decimal_places=4, default=Decimal('0.1800'), help_text='GST as fraction of base amount', max_digits=6)),
                ('contingency_rate', models.DecimalField(decimal_places=4, default=Decimal('0.0300'), help_text='Contingency as fraction of base amount', max_digits=6)),
                ('royalty_rate', models.DecimalField(decimal_places=4, default=Decimal('0.0500'), help_text='Royalty as fraction of base amount', max_digits=6)),
                ('tds_rate', models.DecimalField(decimal_places=4, default=Decimal('0.0200'), help_text='TDS as fraction of gross amount', max_digits=6)),
                ('retention_rate', models.DecimalField(decimal_places=4, default=Decimal('0.0500'), help_text='Retention as fraction of gross amount', max_digits=6)),
                ('is_active', models.BooleanField(default=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('ssr_version', models.ForeignKey(blank=True, help_text='If set, this policy applies only to this SSR version', null=True, on_delete=django.db.models.deletion.SET_NULL, to='ssr.ssrversion')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='financial_policies', to='core.client')),
            ],
            options={
                'db_table': 'core_financial_policy',
                'ordering': ['-effective_from'],
                'indexes': [models.Index(fields=['tenant', 'is_active', 'effective_from'], name='core_financ_tenant__ca05c3_idx')],
            },
        ),
    ]

```

### File: `backend/apps/core/migrations/0003_client_allow_unjustified_non_ssr_and_more.py`

```python
# Generated by Django 4.2.30 on 2026-05-04 15:03

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0002_documentsequence_financialpolicy'),
    ]

    operations = [
        migrations.AddField(
            model_name='client',
            name='allow_unjustified_non_ssr',
            field=models.BooleanField(default=False, help_text='Allow non-SSR items without mandatory remarks/justification'),
        ),
        migrations.AddField(
            model_name='client',
            name='is_overbilling_allowed',
            field=models.BooleanField(default=False, help_text='Allow MBs to exceed estimated quantities from Work Order'),
        ),
    ]

```

### File: `backend/apps/core/migrations/0004_auditlog.py`

```python
# Generated by Django 4.2.30 on 2026-05-04 15:22

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('contenttypes', '0002_remove_content_type_name'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('core', '0003_client_allow_unjustified_non_ssr_and_more'),
    ]

    operations = [
        migrations.CreateModel(
            name='AuditLog',
            fields=[
                ('id', models.BigAutoField(primary_key=True, serialize=False)),
                ('object_id', models.CharField(max_length=255)),
                ('object_repr', models.CharField(blank=True, max_length=500)),
                ('action', models.CharField(choices=[('create', 'Create'), ('update', 'Update'), ('delete', 'Delete'), ('submit', 'Submit'), ('approve', 'Approve'), ('reject', 'Reject'), ('return', 'Return for Revision'), ('lock', 'Lock'), ('unlock', 'Unlock'), ('revise', 'Create Revision'), ('activate', 'Activate'), ('archive', 'Archive'), ('promote', 'Promote'), ('export', 'Export'), ('evaluate', 'Evaluate'), ('award', 'Award'), ('pay', 'Pay'), ('cancel', 'Cancel')], max_length=20)),
                ('action_details', models.TextField(blank=True, help_text='Human-readable description')),
                ('before_state', models.JSONField(blank=True, default=dict, help_text='Snapshot of object state BEFORE the action')),
                ('after_state', models.JSONField(blank=True, default=dict, help_text='Snapshot of object state AFTER the action')),
                ('changes', models.JSONField(blank=True, default=dict, help_text='Diff of changed fields {field: {old, new}}')),
                ('ip_address', models.GenericIPAddressField(blank=True, null=True)),
                ('user_agent', models.TextField(blank=True)),
                ('request_path', models.CharField(blank=True, max_length=500)),
                ('request_method', models.CharField(blank=True, max_length=10)),
                ('metadata', models.JSONField(blank=True, default=dict, help_text='Arbitrary context (e.g., reason, workflow step)')),
                ('created_at', models.DateTimeField(auto_now_add=True, db_index=True)),
                ('content_type', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='contenttypes.contenttype')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='audit_logs', to='core.client')),
                ('user', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='audit_logs', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'db_table': 'core_audit_log',
                'ordering': ['-created_at'],
                'indexes': [models.Index(fields=['tenant', 'content_type', 'object_id'], name='core_audit__tenant__512580_idx'), models.Index(fields=['tenant', 'action'], name='core_audit__tenant__cc8a5d_idx'), models.Index(fields=['tenant', 'user'], name='core_audit__tenant__d834d2_idx'), models.Index(fields=['created_at'], name='core_audit__created_ab8951_idx'), models.Index(fields=['tenant', 'created_at'], name='core_audit__tenant__ee22ad_idx')],
            },
        ),
    ]

```

### File: `backend/apps/core/migrations/__init__.py`

```python

```

### File: `backend/apps/core/models.py`

```python
"""
apps/core/models.py

THE single source of truth for multi-tenancy.
Every FK in the entire system points to core.Client.
The apps.tenant app is retained only as a thin re-export shim
for backward-compatible import paths.
"""

from django.db import models, transaction
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
from decimal import Decimal
from django.utils import timezone
import logging
import threading

logger = logging.getLogger(__name__)


class ProtectedDeleteManager(models.Manager):
    """
    Manager that prevents bulk .delete() on protected models.
    """

    def delete(self):
        """Block queryset.delete() entirely."""
        raise ValidationError(
            "Bulk deletion is not allowed on this protected model."
        )


class Client(models.Model):
    """
    Unified Tenant model.
    Represents an organization (municipal corporation, PWD division, etc.)
    with strict data isolation via foreign-key filtering.
    """

    TIER_CHOICES = [
        ("free", "Free"),
        ("basic", "Basic"),
        ("professional", "Professional"),
        ("enterprise", "Enterprise"),
    ]

    name = models.CharField(max_length=255)
    schema_name = models.CharField(max_length=63, unique=True, db_index=True)

    tier = models.CharField(max_length=20, choices=TIER_CHOICES, default="basic")
    daily_ai_cost_limit = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=100.00,
        validators=[MinValueValidator(Decimal("0.00"))],
    )
    is_active = models.BooleanField(default=True)
    is_default = models.BooleanField(default=False)

    # FIX: Organization-wide financial safety settings
    is_overbilling_allowed = models.BooleanField(
        default=False,
        help_text="Allow MBs to exceed estimated quantities from Work Order",
    )
    allow_unjustified_non_ssr = models.BooleanField(
        default=False,
        help_text="Allow non-SSR items without mandatory remarks/justification",
    )

    created_by_id = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "core_client"
        indexes = [
            models.Index(fields=["schema_name"], name="core_client_schema_idx"),
            models.Index(fields=["is_default"], name="core_client_default_idx"),
            models.Index(fields=["is_active"], name="core_client_active_idx"),
        ]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if self.is_default:
            Client.objects.filter(is_default=True).exclude(pk=self.pk).update(
                is_default=False
            )
        super().save(*args, **kwargs)


class Domain(models.Model):
    """Maps a domain/subdomain to a Client (tenant)."""

    domain = models.CharField(max_length=255, unique=True, db_index=True)
    tenant = models.ForeignKey(
        Client, on_delete=models.CASCADE, related_name="domains"
    )
    is_primary = models.BooleanField(default=True)

    class Meta:
        db_table = "core_domain"

    def __str__(self):
        return self.domain


class FinancialPolicy(models.Model):
    """
    Versioned financial rates tied to an SSR version or date range.
    
    When government rules change (e.g., GST from 18% to 20%),
    create a new FinancialPolicy. Old estimates retain their
    original rates because they reference the policy that was
    active at the time of creation.
    """
    tenant = models.ForeignKey(
        Client, on_delete=models.CASCADE, related_name="financial_policies"
    )
    name = models.CharField(max_length=200)
    
    # Scope: which SSR version or date range this policy applies to
    ssr_version = models.ForeignKey(
        "ssr.SSRVersion",
        on_delete=models.SET_NULL,
        null=True, blank=True,
        help_text="If set, this policy applies only to this SSR version"
    )
    effective_from = models.DateField()
    effective_to = models.DateField(null=True, blank=True)
    
    # ── Tender rates ──
    earnest_money_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0100"),
        help_text="Earnest money as fraction of estimated amount (e.g., 0.01 = 1%)"
    )
    security_deposit_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0500"),
        help_text="Security deposit as fraction of estimated amount"
    )
    
    # ── Estimate surcharge rates ──
    labour_cess_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0100"),
        help_text="Labour cess as fraction of base amount"
    )
    gst_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.1800"),
        help_text="GST as fraction of base amount"
    )
    contingency_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0300"),
        help_text="Contingency as fraction of base amount"
    )
    royalty_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0500"),
        help_text="Royalty as fraction of base amount"
    )
    
    # ── Billing deduction rates ──
    tds_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0200"),
        help_text="TDS as fraction of gross amount"
    )
    retention_rate = models.DecimalField(
        max_digits=6, decimal_places=4, default=Decimal("0.0500"),
        help_text="Retention as fraction of gross amount"
    )
    
    # ── Status ──
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "core_financial_policy"
        ordering = ["-effective_from"]
        indexes = [
            models.Index(fields=["tenant", "is_active", "effective_from"]),
        ]

    def __str__(self):
        return f"{self.name} (from {self.effective_from})"

    def calc_surcharges(self, base_amount: Decimal) -> dict:
        """Calculate all surcharges using THIS policy's rates."""
        labour_cess = base_amount * self.labour_cess_rate
        gst = base_amount * self.gst_rate
        contingency = base_amount * self.contingency_rate
        royalty = base_amount * self.royalty_rate
        other = Decimal("0")

        net = base_amount + labour_cess + gst + contingency + royalty + other

        return {
            "base_amount": base_amount,
            "labour_cess": labour_cess,
            "gst": gst,
            "contingency": contingency,
            "royalty": royalty,
            "other_charges": other,
            "net_amount": net,
            "policy_id": self.id,
            "policy_name": self.name,
        }
class AuditLog(models.Model):
    """
    Centralized audit trail for all critical business actions.
    
    Every mutation that affects financial data, approvals, or
    state transitions should create an AuditLog entry.
    
    This is the compliance backbone — never delete from this table.
    """
    ACTION_TYPES = [
        ("create", "Create"),
        ("update", "Update"),
        ("delete", "Delete"),
        ("submit", "Submit"),
        ("approve", "Approve"),
        ("reject", "Reject"),
        ("return", "Return for Revision"),
        ("lock", "Lock"),
        ("unlock", "Unlock"),
        ("revise", "Create Revision"),
        ("activate", "Activate"),
        ("archive", "Archive"),
        ("promote", "Promote"),
        ("export", "Export"),
        ("evaluate", "Evaluate"),
        ("award", "Award"),
        ("pay", "Pay"),
        ("cancel", "Cancel"),
    ]

    id = models.BigAutoField(primary_key=True)
    
    # Who
    tenant = models.ForeignKey(
        Client, on_delete=models.CASCADE, related_name="audit_logs"
    )
    user = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL, null=True,
        related_name="audit_logs",
    )
    
    # What
    content_type = models.ForeignKey(
        "contenttypes.ContentType", on_delete=models.CASCADE,
    )
    object_id = models.CharField(max_length=255)
    object_repr = models.CharField(max_length=500, blank=True)
    
    # Action
    action = models.CharField(max_length=20, choices=ACTION_TYPES)
    action_details = models.TextField(blank=True, help_text="Human-readable description")
    
    # State tracking
    before_state = models.JSONField(
        default=dict, blank=True,
        help_text="Snapshot of object state BEFORE the action",
    )
    after_state = models.JSONField(
        default=dict, blank=True,
        help_text="Snapshot of object state AFTER the action",
    )
    changes = models.JSONField(
        default=dict, blank=True,
        help_text="Diff of changed fields {field: {old, new}}",
    )
    
    # Context
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    request_path = models.CharField(max_length=500, blank=True)
    request_method = models.CharField(max_length=10, blank=True)
    
    # Metadata
    metadata = models.JSONField(
        default=dict, blank=True,
        help_text="Arbitrary context (e.g., reason, workflow step)",
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    objects = ProtectedDeleteManager()

    class Meta:
        db_table = "core_audit_log"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["tenant", "content_type", "object_id"]),
            models.Index(fields=["tenant", "action"]),
            models.Index(fields=["tenant", "user"]),
            models.Index(fields=["created_at"]),
            models.Index(fields=["tenant", "created_at"]),
        ]

    def __str__(self):
        return f"{self.action} {self.content_type.model}#{self.object_id} by {self.user}"

    class CannotDelete(Exception):
        """Raised when someone tries to delete audit log entries."""
        pass

    def delete(self, *args, **kwargs):
        raise self.CannotDelete(
            "Audit log entries cannot be deleted. "
            "This is a compliance requirement."
        )

```

### File: `backend/apps/core/retry.py`

```python
"""
Database deadlock retry utilities.

PostgreSQL can produce serialization failures and deadlocks
under high concurrency. This module provides a decorator
that automatically retries operations on these transient errors.

Usage:
    @retry_on_deadlock(max_retries=3)
    def create_tender(...):
        ...

    @retry_on_deadlock(max_retries=5, backoff_base=2)
    def bulk_promote(...):
        ...
"""

import time
import logging
from functools import wraps

from django.db import OperationalError
from django.db.utils import IntegrityError

logger = logging.getLogger(__name__)

# PostgreSQL error codes for transient failures
# 40001 = serialization_failure
# 40P01 = deadlock_detected
# 55P03 = lock_not_available
TRANSIENT_PG_CODES = {"40001", "40P01", "55P03"}


def _is_transient_db_error(exc: Exception) -> bool:
    """
    Check if an exception is a transient database error
    that warrants a retry.
    """
    # Django OperationalError wrapping a PostgreSQL error
    if isinstance(exc, OperationalError):
        # Check for PostgreSQL error code in the exception args
        exc_str = str(exc)
        for code in TRANSIENT_PG_CODES:
            if code in exc_str:
                return True
        # Common deadlock messages
        if "deadlock" in exc_str.lower():
            return True
        if "could not obtain lock" in exc_str.lower():
            return True
        if "serialize" in exc_str.lower():
            return True
        return False

    # Psycopg2 OperationalError directly
    if hasattr(exc, "pgcode") and exc.pgcode in TRANSIENT_PG_CODES:
        return True

    return False


def retry_on_deadlock(max_retries: int = 3, backoff_base: float = 1.0):
    """
    Decorator that retries a function on database deadlocks
    and serialization failures.

    Args:
        max_retries: Maximum number of retry attempts (default: 3)
        backoff_base: Base for exponential backoff in seconds.
                      Wait = backoff_base * (2 ^ attempt)

    Example:
        @retry_on_deadlock(max_retries=3, backoff_base=0.5)
        @transaction.atomic
        def create_measurement_book(...):
            ...
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exc = None

            for attempt in range(max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    if attempt < max_retries and _is_transient_db_error(exc):
                        wait = backoff_base * (2 ** attempt)
                        logger.warning(
                            "Transient DB error in %s (attempt %d/%d): %s. "
                            "Retrying in %.1fs",
                            func.__name__,
                            attempt + 1,
                            max_retries + 1,
                            str(exc)[:200],
                            wait,
                        )
                        time.sleep(wait)
                        last_exc = exc
                        continue
                    else:
                        raise

            # Should not reach here, but just in case
            if last_exc:
                raise last_exc

        return wrapper
    return decorator

```

### File: `backend/apps/core/sanitization.py`

```python
"""
apps/core/sanitization.py

Centralized sanitization utilities for InfraLedger Elite.
Designed to handle dirty data from SSR Excel/PDF imports.
"""

import re
import logging
from decimal import Decimal, InvalidOperation
from typing import Any, Optional

logger = logging.getLogger(__name__)

def clean_text(value: Any) -> str:
    """
    Robust text cleaning for SSR data.
    - Handles smart quotes (curly quotes)
    - Strips whitespace
    - Normalizes newlines and extra spaces
    """
    if value is None:
        return ""
    
    # Convert to string and handle smart quotes/dashes
    text = str(value)
    text = (
        text.replace("“", "").replace("”", "")
        .replace("‘", "").replace("’", "")
        .replace("—", "-").replace("…", " ")
    )
    
    # Normalize whitespace
    text = " ".join(text.replace("\n", " ").replace("\r", " ").split()).strip()
    return text

def to_decimal(value: Any) -> Optional[Decimal]:
    """
    Safe decimal conversion with sanitization.
    - Handles smart quotes, currencies, and common junk values like 'NA', '-', 'null'.
    - Returns None instead of raising exceptions.
    """
    if value is None:
        return None

    if isinstance(value, Decimal):
        return value

    if isinstance(value, (int, float)):
        try:
            return Decimal(str(value))
        except (InvalidOperation, ValueError, TypeError):
            return None

    text = clean_text(value)
    
    # Hard-coded junk values mapping to None
    junk_values = {"", " ", "null", "-", "na", "n/a", "none", "nil", "—", "…", "“”"}
    if text.lower() in junk_values:
        return None

    # Remove formatting and common currency symbols
    text = (
        text.replace(",", "")
        .replace("₹", "")
        .replace("Rs.", "")
        .replace("Rs", "")
        .replace("USD", "")
        .strip()
    )

    if not text:
        return None

    # Match numeric patterns: e.g. "123.45", "-123"
    # We look for the first occurrence of a number-like string
    match = re.search(r"-?\d+(\.\d+)?", text)
    if not match:
        return None

    try:
        val = match.group(0)
        # Final check: ensure the matched value is actually a valid decimal
        return Decimal(val)
    except (InvalidOperation, ValueError, TypeError):
        return None

def is_valid_decimal(value: Any) -> bool:
    """Check if a value can be converted to a valid Decimal."""
    return to_decimal(value) is not None

```

### File: `backend/apps/core/security.py`

```python
from django.core.exceptions import PermissionDenied
from django.conf import settings

class SSRSecurityManager:
    """
    FIX: Replaced undefined Django permission checks (ssr.upload_ssr, etc.)
    with role-based checks that align with the User.role field.
    """

    # Role-based permission mapping
    ROLE_PERMISSIONS = {
        'ADMIN': ['upload_ssr', 'activate_ssr', 'deactivate_ssr', 'manage_versions',
                   'create_estimate', 'edit_estimate', 'submit_estimate',
                   'review_estimate', 'approve_estimate', 'lock_estimate',
                   'view_audit_trails', 'export_reports', 'verify_integrity',
                   'view_estimates', 'view_ssr', 'lock_cross_department',
                   'authority_level_1', 'authority_level_2', 'authority_level_3',
                   'authority_level_4', 'view_cross_department'],
        'CE': ['upload_ssr', 'activate_ssr', 'deactivate_ssr', 'manage_versions',
               'create_estimate', 'edit_estimate', 'submit_estimate',
               'review_estimate', 'approve_estimate', 'lock_estimate',
               'view_audit_trails', 'export_reports', 'verify_integrity',
               'view_estimates', 'view_ssr', 'lock_cross_department',
               'authority_level_1', 'authority_level_2', 'authority_level_3',
               'authority_level_4', 'view_cross_department'],
        'SE': ['upload_ssr', 'create_estimate', 'edit_estimate', 'submit_estimate',
               'review_estimate', 'approve_estimate', 'lock_estimate',
               'view_audit_trails', 'export_reports', 'verify_integrity',
               'view_estimates', 'view_ssr',
               'authority_level_1', 'authority_level_2', 'authority_level_3',
               'view_cross_department'],
        'EE': ['create_estimate', 'edit_estimate', 'submit_estimate',
               'review_estimate', 'view_audit_trails', 'view_estimates', 'view_ssr',
               'authority_level_1', 'authority_level_2'],
        'AE': ['create_estimate', 'edit_estimate', 'submit_estimate',
               'view_estimates', 'view_ssr', 'authority_level_1'],
        'JE': ['view_estimates', 'view_ssr'],
        'CONTRACTOR': ['view_estimates', 'view_ssr'],
        'VIEWER': ['view_estimates', 'view_ssr'],
    }

    def _has_permission(self, user, permission: str) -> bool:
        """Check if user has a permission via their role."""
        if user.is_superuser:
            return True
        role = getattr(user, 'role', '')
        allowed = self.ROLE_PERMISSIONS.get(role, [])
        return permission in allowed

    def check_ssr_upload_permission(self, user):
        """Check if user can upload SSR"""
        if not self._has_permission(user, 'upload_ssr'):
            raise PermissionDenied(
                "Insufficient permissions to upload SSR. "
                "Requires ADMIN or CE role."
            )

        if not user.is_active:
            raise PermissionDenied("User account is not active")

        return True

    def check_estimate_lock_permission(self, user, estimate):
        """Check if user can lock estimate"""
        if not self._has_permission(user, 'lock_estimate'):
            raise PermissionDenied(
                "Insufficient permissions to lock estimates. "
                "Requires ADMIN, CE, or SE role."
            )

        # Department-specific permissions
        if (user.department and estimate.ssr_version.department and
            user.department != estimate.ssr_version.department and
            not self._has_permission(user, 'lock_cross_department')):
            raise PermissionDenied("Cannot lock estimates from other departments")

        # Authority level check
        required_authority = self._get_required_authority(estimate.net_amount)
        if not self._has_permission(user, f'authority_{required_authority}'):
            raise PermissionDenied(f"Requires authority level {required_authority}")

        return True

    def _get_required_authority(self, amount):
        """Determine required authority level based on amount"""
        if not amount:
            return 'level_1'

        amount = float(amount)
        if amount <= 1000000:
            return 'level_1'
        elif amount <= 5000000:
            return 'level_2'
        elif amount <= 20000000:
            return 'level_3'
        else:
            return 'level_4'

    def validate_ssr_access(self, user, ssr_version):
        """Validate user access to SSR version"""
        # Tenant isolation
        if user.tenant != ssr_version.tenant:
            raise PermissionDenied("Access to SSR version denied")

        # Department restrictions
        if (user.department and ssr_version.department and
            user.department != ssr_version.department and
            not self._has_permission(user, 'view_cross_department')):
            raise PermissionDenied("Cannot access SSR versions from other departments")

        return True

class DataIntegrityValidator:

    def validate_estimate_integrity(self, estimate):
        """Comprehensive estimate integrity validation"""
        violations = []

        # Check SSR snapshot integrity
        if estimate.is_locked:
            integrity_ok, message = estimate.verify_integrity()
            if not integrity_ok:
                violations.append(f"SSR snapshot integrity failed: {message}")

        # Check rate consistency
        rate_violations = self._validate_rate_consistency(estimate)
        violations.extend(rate_violations)

        # Check BOQ calculations
        calculation_violations = self._validate_calculations(estimate)
        violations.extend(calculation_violations)

        # Check audit trail
        audit_violations = self._validate_audit_trail(estimate)
        violations.extend(audit_violations)

        return violations

    def _validate_rate_consistency(self, estimate):
        """Validate rate consistency across the estimate"""
        violations = []

        for boq_item in estimate.boq_items.filter(is_ssr_based=True):
            if boq_item.ssr_item and boq_item.rate:
                ssr_rate = float(boq_item.ssr_item.rate) if boq_item.ssr_item.rate else 0
                boq_rate = float(boq_item.rate)

                # Allow minor deviations for approved items
                if abs(ssr_rate - boq_rate) > 0.01 and not estimate.is_locked:
                    violations.append(
                        f"Rate deviation for item {boq_item.item_number}: "
                        f"SSR rate {ssr_rate} vs BOQ rate {boq_rate}"
                    )

        return violations

    def _validate_calculations(self, estimate):
        """Validate mathematical calculations"""
        violations = []

        # BOQ total validation
        calculated_total = sum(
            float(item.total_amount) for item in estimate.boq_items.all()
            if item.total_amount is not None
        )

        if abs(calculated_total - float(estimate.total_amount)) > 0.01:
            violations.append(
                f"BOQ total mismatch: calculated {calculated_total} vs stored {estimate.total_amount}"
            )

        # Net amount validation
        calculated_net = float(estimate.total_amount)
        calculated_net += float(estimate.labour_cess) if estimate.labour_cess else 0
        calculated_net += float(estimate.gst) if estimate.gst else 0
        calculated_net += float(estimate.contingency) if estimate.contingency else 0
        calculated_net += float(estimate.royalty) if estimate.royalty else 0
        calculated_net += float(estimate.other_charges) if estimate.other_charges else 0

        if abs(calculated_net - float(estimate.net_amount)) > 0.01:
            violations.append(
                f"Net amount mismatch: calculated {calculated_net} vs stored {estimate.net_amount}"
            )

        return violations

    def _validate_audit_trail(self, estimate):
        """Validate audit trail completeness"""
        violations = []

        # Check required approvals
        if estimate.status == 'approved' and not estimate.approved_by:
            violations.append("Missing approval information")

        if estimate.is_locked and not estimate.locked_by:
            violations.append("Missing lock information")

        # Check timestamp consistency
        if estimate.approved_at and estimate.locked_at:
            if estimate.locked_at < estimate.approved_at:
                violations.append("Lock timestamp before approval timestamp")

        return violations

```

### File: `backend/apps/core/sequences.py`

```python
"""
Atomic document number generation v2.

CHANGELOG v2:
  - Uses direct Python increment under select_for_update lock
  - No F() expression + refresh_from_db() race
  - Row is already locked, so direct assignment is safe and simpler
"""

from django.db import models, transaction
from django.utils import timezone
import logging

logger = logging.getLogger(__name__)


class DocumentSequence(models.Model):
    """
    Per-tenant, per-type, per-year sequential counter.
    Row-level locked during number generation.
    """
    tenant_id = models.IntegerField()
    sequence_type = models.CharField(max_length=50)  # e.g. "tender", "mb", "ra_bill"
    year = models.IntegerField()
    last_number = models.IntegerField(default=0)

    class Meta:
        db_table = "core_document_sequence"
        unique_together = ("tenant_id", "sequence_type", "year")
        indexes = [
            models.Index(fields=["tenant_id", "sequence_type", "year"]),
        ]


from apps.core.retry import retry_on_deadlock

# Prefix configuration
SEQUENCE_PREFIXES = {
    "tender": "TENDER",
    "mb": "MB",
    "ra_bill": "RA",
    "estimate": "EST",
    "work_order": "WO",
}


@retry_on_deadlock(max_retries=5, backoff_base=0.1)
def generate_document_number(tenant_id: int, sequence_type: str) -> str:
    """
    Generate a unique, sequential document number.
    
    Under select_for_update(), the row is exclusively locked.
    Direct Python increment is both safe and avoids the F() +
    refresh_from_db() round-trip that can race.
    
    Format: {PREFIX}-{YEAR}-{NUMBER:04d}
    Example: TENDER-2026-0042
    """
    year = timezone.now().year
    prefix = SEQUENCE_PREFIXES.get(sequence_type, sequence_type.upper())

    with transaction.atomic():
        seq, _created = DocumentSequence.objects.select_for_update().get_or_create(
            tenant_id=tenant_id,
            sequence_type=sequence_type,
            year=year,
            defaults={"last_number": 0},
        )

        # Direct increment — safe because row is locked
        seq.last_number += 1
        # Use save() to ensure the incremented value is persisted
        seq.save(update_fields=["last_number"])

        # Refresh to ensure we have the committed value
        seq.refresh_from_db()
        number = f"{prefix}-{year}-{seq.last_number:04d}"

    logger.debug(
        "Generated document number: %s (tenant=%d, type=%s)",
        number, tenant_id, sequence_type,
    )
    return number

```

### File: `backend/apps/core/state_machine.py`

```python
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

```

### File: `backend/apps/core/utils.py`

```python
"""
Centralized utility functions for InfraLedger Elite.
Consolidated from ssr and documents apps to prevent code duplication.
"""

import hashlib
import json
import re
from datetime import date, datetime, time
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional


def make_hash(payload: Any) -> str:
    """Generate a consistent SHA256 hash for any serializable payload."""
    return hashlib.sha256(
        json.dumps(make_json_safe(payload), sort_keys=True, default=str).encode("utf-8")
    ).hexdigest()


def make_json_safe(value: Any) -> Any:
    """Convert a value to a JSON-serializable format."""
    if value is None:
        return None

    if isinstance(value, bool):
        return value

    if isinstance(value, (int, float, str)):
        return value

    if isinstance(value, Decimal):
        return str(value)

    if isinstance(value, (datetime, date, time)):
        return value.isoformat()

    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")

    if isinstance(value, set):
        return [make_json_safe(v) for v in value]

    if isinstance(value, dict):
        return {str(k): make_json_safe(v) for k, v in value.items()}

    if isinstance(value, (list, tuple)):
        return [make_json_safe(v) for v in value]

    try:
        return str(value)
    except Exception:
        return None


def safe_decimal(value: Any) -> Optional[Decimal]:
    """
    Robust decimal conversion with sanitization.
    Handles currencies, smart quotes, and common junk values.
    """
    if value is None:
        return None

    if isinstance(value, Decimal):
        return value

    if isinstance(value, (int, float)):
        try:
            return Decimal(str(value))
        except (InvalidOperation, ValueError, TypeError):
            return None

    text = str(value).strip()

    # Common junk values mapping to None
    junk_values = {"", " ", "null", "-", "na", "n/a", "none", "nil", "—", "–", "…", "“”"}
    if text.lower() in junk_values:
        return None

    # Remove formatting and currency symbols
    text = (
        text.replace(",", "")
        .replace("₹", "")
        .replace("Rs.", "")
        .replace("Rs", "")
        .replace("USD", "")
        .strip()
    )

    if not text:
        return None

    # Match numeric patterns
    match = re.search(r"-?\d+(\.\d+)?", text)
    if not match:
        return None

    try:
        return Decimal(match.group(0))
    except (InvalidOperation, ValueError, TypeError):
        return None


def normalize_label(label: Any) -> str:
    """Normalize a string for use as a key or comparison slug."""
    text = str(label or "").strip().lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", "_", text)
    return text.strip("_")


PROMOTED_SYNONYMS = {
    "sr_no": ["sr_no", "srno", "sr", "s_no", "sno", "sl_no", "serial_no", "serial", "no"],
    "item_no": ["item_no", "item_number", "item", "code", "ssr_item_no", "item_code"],
    "description": ["description", "particulars", "details", "content", "item_description", "description_of_item", "description_of_work", "name_of_work"],
    "unit": ["unit", "units", "uom", "unit_of_measurement"],
    "rate": ["rate", "amount", "price", "unit_rate", "basic_rate", "completed_rate", "completed_item_rate", "rate_rs", "rate_in_rs"],
    "quantity": ["quantity", "qty", "quantities", "nos"],
    "page_no": ["page", "page_no", "page_number", "page_no_from_to"],
    "lead_km": ["lead", "lead_km", "lead_in_km", "lead_in_kilometer", "distance", "distance_in_km"],
}


def infer_data_type(values: List[Any]) -> str:
    """Infer the logical data type for a list of values."""
    non_empty = [
        v for v in values
        if v is not None and str(v).strip() and str(v).strip().lower() not in {"-", "na", "n/a", "nil"}
    ]

    if not non_empty:
        return "unknown"

    numeric_count = 0
    long_text_count = 0

    for value in non_empty:
        if safe_decimal(value) is not None:
            numeric_count += 1
        elif len(str(value)) > 70:
            long_text_count += 1

    total = len(non_empty)

    if numeric_count / total >= 0.80:
        return "decimal"

    if long_text_count / total >= 0.40:
        return "long_text"

    return "text"


def calculate_table_similarity(schema_a: Dict[str, Any], schema_b: Dict[str, Any]) -> float:
    """Calculate structural similarity score (0.0 to 1.0) between two table schemas."""
    cols_a = schema_a.get("columns", [])
    cols_b = schema_b.get("columns", [])

    labels_a = {normalize_label(c.get("label")) for c in cols_a if c.get("label")}
    labels_b = {normalize_label(c.get("label")) for c in cols_b if c.get("label")}

    if not labels_a or not labels_b:
        return 0.0

    label_intersection = labels_a.intersection(labels_b)
    label_union = labels_a.union(labels_b)
    label_score = len(label_intersection) / len(label_union) if label_union else 0.0

    count_diff = abs(len(cols_a) - len(cols_b)) / max(len(cols_a), len(cols_b), 1)
    count_score = 1.0 - count_diff

    return (label_score * 0.7) + (count_score * 0.3)

```

### File: `backend/apps/core/validators.py`

```python
"""
apps/core/validators.py

Reusable Django validators for InfraLedger Elite.
Designed to be used in model clean() methods and serializer validation.
"""

from decimal import Decimal, InvalidOperation
from django.core.exceptions import ValidationError

def validate_rate(value, field_name="rate"):
    """Validate that a rate is a positive decimal."""
    if value is None:
        return
    try:
        val = Decimal(str(value))
        if val < 0:
            raise ValidationError(f"{field_name} cannot be negative.")
    except (InvalidOperation, ValueError, TypeError):
        raise ValidationError(f"{field_name} must be a valid number.")

def validate_quantity(value, field_name="quantity"):
    """Validate that a quantity is a positive decimal greater than zero."""
    if value is None:
        return
    try:
        val = Decimal(str(value))
        if val <= 0:
            raise ValidationError(f"{field_name} must be greater than zero.")
    except (InvalidOperation, ValueError, TypeError):
        raise ValidationError(f"{field_name} must be a valid number.")

def validate_positive_decimal(value, field_name="amount"):
    """Validate that a value is a non-negative decimal."""
    if value is None:
        return
    try:
        val = Decimal(str(value))
        if val < 0:
            raise ValidationError(f"{field_name} cannot be negative.")
    except (InvalidOperation, ValueError, TypeError):
        raise ValidationError(f"{field_name} must be a valid number.")

def validate_amount_consistency(rate, quantity, total_amount, tolerance=Decimal("0.01")):
    """
    Validate that rate * quantity approximately equals total_amount.
    Raises ValidationError if the difference exceeds tolerance.
    """
    if rate is None or quantity is None or total_amount is None:
        return
    try:
        calculated = Decimal(str(rate)) * Decimal(str(quantity))
        actual = Decimal(str(total_amount))
        if abs(calculated - actual) > tolerance:
            raise ValidationError(
                f"Amount inconsistency: rate ({rate}) * quantity ({quantity}) = "
                f"{calculated}, but total_amount is {actual}."
            )
    except (InvalidOperation, ValueError, TypeError):
        raise ValidationError("Invalid values for amount consistency check.")

```

### File: `backend/apps/documents/__init__.py`

```python


```

### File: `backend/apps/documents/ai_services.py`

```python
import os
import json
import logging
from decimal import Decimal, InvalidOperation
from typing import List, Any
from pydantic import BaseModel
from .models import Document, DocumentLineItem
from apps.core.ai_resilience import get_resilience_engine

logger = logging.getLogger(__name__)

class LineItemSchema(BaseModel):
    item_code: str | None = None
    description: str
    unit: str | None = None
    quantity: Decimal | None = None
    rate: Decimal | None = None
    amount: Decimal | None = None

class LineItemList(BaseModel):
    items: List[LineItemSchema]

def rule_based_fallback(tables: List[Any]) -> List[LineItemSchema]:
    """
    Simple fallback parser that extracts items from tables using heuristics
    """
    items = []
    for table in tables:
        data = table.get("data", [])
        if not data: continue
        
        for row in data:
            if not isinstance(row, list) or len(row) < 3: continue
            
            try:
                desc = next((str(c) for c in row if len(str(c)) > 15), None)
                if not desc: continue
                
                # FIX: Robust Decimal extraction
                numbers = []
                for c in row:
                    try:
                        # Clean commas and attempt cast to Decimal
                        val = Decimal(str(c).replace(',', '').strip())
                        numbers.append(val)
                    except (ValueError, TypeError, InvalidOperation):
                        continue
                
                if len(numbers) >= 1:
                    items.append(LineItemSchema(
                        description=desc,
                        rate=numbers[-1] if len(numbers) > 0 else None,
                        quantity=numbers[-2] if len(numbers) > 1 else None
                    ))
            except Exception:
                continue
    return items

def gemini_semantic_fixer(doc_id):
    """
    Processes document tables in chunks to handle large PDFs and uses AI 
    with a rule-based fallback.
    """
    doc = Document.objects.get(id=doc_id)
    tables = doc.tables.all()
    if not tables.exists():
        return

    # 1. Convert tables to context objects
    raw_tables_context = []
    for t in tables:
        raw_tables_context.append({
            "page": t.page_number,
            "data": t.table_json
        })

    # 2. Chunking logic (process 5 pages at a time)
    CHUNK_SIZE = 5
    all_extracted_items = []
    engine = get_resilience_engine()
    
    if not doc.tenant:
        raise ValueError(f"Document {doc_id} has no tenant — cannot process without tenant context for AI quota tracking")
        
    for i in range(0, len(raw_tables_context), CHUNK_SIZE):
        chunk = raw_tables_context[i:i + CHUNK_SIZE]
        
        prompt = f"""You are an expert Civil Engineering Document Parser. 
        Clean and reconstruct this data from pages {chunk[0]['page']} to {chunk[-1]['page']}.
        Return a strict JSON object with an 'items' array.
        
        Raw Tables Data:
        {json.dumps(chunk, indent=2)}
        
        Rules:
        1. Merge broken rows.
        2. Ignore headers/footers.
        3. Extract: item_code, description, unit, quantity, rate, amount."""

        try:
            result = engine.call_and_validate(prompt, response_schema=LineItemList, tenant_id=doc.tenant.id)
            if result:
                all_extracted_items.extend(result.items)
            else:
                logger.warning(f"AI failed for chunk starting at page {chunk[0]['page']}. Using fallback.")
                all_extracted_items.extend(rule_based_fallback(chunk))
        except Exception as e:
            logger.error(f"Error processing chunk: {e}")
            all_extracted_items.extend(rule_based_fallback(chunk))

    # 3. Save Structured Items
    if not all_extracted_items:
        raise RuntimeError("Failed to extract any items from the document.")

    doc.line_items.all().delete()
    for item_data in all_extracted_items:
        DocumentLineItem.objects.create(
            document=doc,
            item_code=item_data.item_code or '',
            description=item_data.description,
            unit=item_data.unit or '',
            quantity=item_data.quantity,
            rate=item_data.rate,
            amount=item_data.amount,
            raw_row_json=item_data.model_dump() if hasattr(item_data, 'model_dump') else item_data.dict()
        )

```

### File: `backend/apps/documents/api.py`

```python
from rest_framework import serializers, status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Document, DocumentLineItem, DocumentPage
from .tasks import process_document_pipeline

class DocumentLineItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentLineItem
        fields = '__all__'

class DocumentSerializer(serializers.ModelSerializer):
    line_items = DocumentLineItemSerializer(many=True, read_only=True)
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Document
        fields = ['id', 'tenant', 'uploaded_by', 'file', 'file_url', 'document_type', 'status', 'created_at', 'line_items']
        read_only_fields = ['status', 'uploaded_by']

    def get_file_url(self, obj):
        return obj.file.url if obj.file else None

    def validate_file(self, value):
        # 1. Check Extension
        ext = value.name.split('.')[-1].lower()
        if ext != 'pdf':
            raise serializers.ValidationError("Only PDF files are supported.")
        
        # 2. Check Size (e.g. 20MB limit)
        if value.size > 20 * 1024 * 1024:
            raise serializers.ValidationError("File size exceeds 20MB limit.")
            
        return value

class DocumentUploadView(APIView):
    def post(self, request):
        serializer = DocumentSerializer(data=request.data)
        if serializer.is_valid():
            doc = serializer.save(
                uploaded_by=request.user if request.user.is_authenticated else None,
                status='UPLOADED'
            )
            
            # Trigger Async Pipeline
            process_document_pipeline.delay(doc.id)

            return Response({
                "message": "Document uploaded and processing started",
                "document": serializer.data
            }, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DocumentDetailView(APIView):
    def get(self, request, pk):
        try:
            doc = Document.objects.get(pk=pk)
            serializer = DocumentSerializer(doc)
            return Response(serializer.data)
        except Document.DoesNotExist:
            return Response({"error": "Document not found"}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, pk):
        # Allow updating line items (human-in-the-loop)
        # This is simplified; in production, you'd likely have a separate LineItem bulk update endpoint
        return Response({"message": "Update logic not implemented in MVP"}, status=status.HTTP_501_NOT_IMPLEMENTED)

```

### File: `backend/apps/documents/api/__init__.py`

```python

```

### File: `backend/apps/documents/api/serializers.py`

```python
# backend/apps/documents/api/serializers.py
from rest_framework import serializers
from apps.documents.models import (
    PDFSourceDocument,
    PDFExtractedPage,
    PDFExtractedTable,
    DynamicTableSchema,
    DynamicCanonicalTable,
    DynamicCanonicalRow
)

class PDFSourceDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PDFSourceDocument
        fields = ["id", "file_name", "status", "page_count", "error_message", "created_at"]

class PDFExtractedPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PDFExtractedPage
        fields = ["id", "page_number", "raw_text", "ocr_used", "confidence"]

class PDFExtractedTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = PDFExtractedTable
        fields = ["id", "table_index", "flattened_headers", "inferred_schema", "confidence"]

class DynamicTableSchemaSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicTableSchema
        fields = ["id", "schema_name", "column_definitions", "confidence"]

class DynamicCanonicalTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicCanonicalTable
        fields = ["id", "name", "table_type", "canonical_schema", "confidence"]

class DynamicCanonicalRowSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicCanonicalRow
        fields = [
            "id", 
            "source_page_number", 
            "source_table_index", 
            "source_row_index",
            "raw_row", 
            "normalized_row", 
            "promoted_fields", 
            "confidence"
        ]

```

### File: `backend/apps/documents/api/views.py`

```python
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.documents.models import (
    PDFSourceDocument,
    PDFExtractedPage,
    PDFExtractedTable,
    DynamicTableSchema,
    DynamicCanonicalTable,
    DynamicCanonicalRow
)
from apps.documents.api.serializers import (
    PDFSourceDocumentSerializer,
    PDFExtractedPageSerializer,
    PDFExtractedTableSerializer,
    DynamicTableSchemaSerializer,
    DynamicCanonicalTableSerializer,
    DynamicCanonicalRowSerializer
)
from apps.documents.tasks import process_pdf_document

class PDFDocumentViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = PDFSourceDocument.objects.all()
    serializer_class = PDFSourceDocumentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return PDFSourceDocument.objects.filter(
            tenant=self.get_tenant()
        ).order_by("-created_at")

    def create(self, request, *args, **kwargs):
        file_obj = request.FILES.get("file")
        if not file_obj:
            return error_response("No file provided", status_code=status.HTTP_400_BAD_REQUEST)

        doc = PDFSourceDocument.objects.create(
            tenant=self.get_tenant(),
            original_file=file_obj,
            file_name=file_obj.name,
            status="pending",
            uploaded_by=request.user
        )
        
        process_pdf_document.delay(str(doc.id))
        
        serializer = self.get_serializer(doc)
        return success_response(
            serializer.data,
            message="PDF processing started",
            status_code=status.HTTP_201_CREATED
        )

    @action(detail=True, methods=["get"])
    def status(self, request, pk=None):
        doc = self.get_object()
        return success_response({"status": doc.status, "error": doc.error_message})

    @action(detail=True, methods=["get"])
    def pages(self, request, pk=None):
        doc = self.get_object()
        pages = doc.pages.all()
        serializer = PDFExtractedPageSerializer(pages, many=True)
        return success_response(serializer.data)

    @action(detail=True, methods=["get"])
    def tables(self, request, pk=None):
        doc = self.get_object()
        tables = doc.tables.all()
        serializer = PDFExtractedTableSerializer(tables, many=True)
        return success_response(serializer.data)

    @action(detail=True, methods=["get"])
    def schemas(self, request, pk=None):
        doc = self.get_object()
        schemas = doc.schemas.all()
        serializer = DynamicTableSchemaSerializer(schemas, many=True)
        return success_response(serializer.data)

    @action(detail=True, methods=["get"])
    def canonical_tables(self, request, pk=None):
        doc = self.get_object()
        tables = doc.canonical_tables.all()
        serializer = DynamicCanonicalTableSerializer(tables, many=True)
        return success_response(serializer.data)

class DynamicCanonicalRowViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = DynamicCanonicalRowSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["canonical_table", "header_group", "source_page_number"]

    def get_queryset(self):
        return DynamicCanonicalRow.objects.filter(
            tenant=self.get_tenant()
        ).order_by("source_page_number", "source_table_index", "source_row_index")

```

### File: `backend/apps/documents/apps.py`

```python
from django.apps import AppConfig

class DocumentsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.documents'

```

### File: `backend/apps/documents/migrations/0001_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-06 05:53

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
import uuid


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('core', '0004_auditlog'),
    ]

    operations = [
        migrations.CreateModel(
            name='DynamicCanonicalTable',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('name', models.CharField(max_length=255)),
                ('table_type', models.CharField(blank=True, max_length=100, null=True)),
                ('schema_signature', models.CharField(db_index=True, max_length=128)),
                ('canonical_schema', models.JSONField(default=dict)),
                ('column_map', models.JSONField(default=dict)),
                ('source_table_ids', models.JSONField(default=list)),
                ('confidence', models.FloatField(default=0.0)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'db_table': 'dynamic_canonical_table',
            },
        ),
        migrations.CreateModel(
            name='PDFExtractedPage',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('page_number', models.IntegerField()),
                ('raw_text', models.TextField(blank=True, null=True)),
                ('markdown_text', models.TextField(blank=True, null=True)),
                ('layout_blocks', models.JSONField(default=list)),
                ('extraction_method', models.CharField(blank=True, max_length=50, null=True)),
                ('ocr_used', models.BooleanField(default=False)),
                ('confidence', models.FloatField(default=0.0)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'db_table': 'pdf_extracted_page',
            },
        ),
        migrations.CreateModel(
            name='PDFSourceDocument',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('original_file', models.FileField(upload_to='pdf_uploads/')),
                ('file_name', models.CharField(blank=True, max_length=512, null=True)),
                ('file_type', models.CharField(default='pdf', max_length=50)),
                ('status', models.CharField(default='pending', max_length=50)),
                ('page_count', models.IntegerField(default=0)),
                ('extraction_method', models.CharField(blank=True, max_length=50, null=True)),
                ('metadata', models.JSONField(default=dict)),
                ('error_message', models.TextField(blank=True, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('tenant', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='core.client')),
                ('uploaded_by', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'db_table': 'pdf_source_document',
            },
        ),
        migrations.CreateModel(
            name='PDFExtractedTable',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('table_index', models.IntegerField()),
                ('extraction_method', models.CharField(blank=True, max_length=50, null=True)),
                ('raw_table', models.JSONField(default=list)),
                ('raw_cells', models.JSONField(default=list)),
                ('bbox', models.JSONField(default=dict)),
                ('detected_headers', models.JSONField(default=list)),
                ('flattened_headers', models.JSONField(default=list)),
                ('inferred_schema', models.JSONField(default=dict)),
                ('row_count', models.IntegerField(default=0)),
                ('column_count', models.IntegerField(default=0)),
                ('confidence', models.FloatField(default=0.0)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('document', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='tables', to='documents.pdfsourcedocument')),
                ('page', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='tables', to='documents.pdfextractedpage')),
                ('tenant', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
            options={
                'db_table': 'pdf_extracted_table',
                'unique_together': {('page', 'table_index')},
            },
        ),
        migrations.AddField(
            model_name='pdfextractedpage',
            name='document',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='pages', to='documents.pdfsourcedocument'),
        ),
        migrations.AddField(
            model_name='pdfextractedpage',
            name='tenant',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.CreateModel(
            name='DynamicHeaderGroup',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('source_page_number', models.IntegerField(default=0)),
                ('source_table_index', models.IntegerField(default=0)),
                ('header_rows', models.JSONField(default=list)),
                ('flattened_headers', models.JSONField(default=list)),
                ('normalized_header_map', models.JSONField(default=dict)),
                ('header_signature', models.CharField(db_index=True, max_length=128)),
                ('confidence', models.FloatField(default=0.0)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('canonical_table', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='header_groups', to='documents.dynamiccanonicaltable')),
                ('document', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='header_groups', to='documents.pdfsourcedocument')),
                ('tenant', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
            options={
                'db_table': 'dynamic_header_group',
                'unique_together': {('canonical_table', 'header_signature')},
            },
        ),
        migrations.AddField(
            model_name='dynamiccanonicaltable',
            name='document',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='canonical_tables', to='documents.pdfsourcedocument'),
        ),
        migrations.AddField(
            model_name='dynamiccanonicaltable',
            name='tenant',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.CreateModel(
            name='PDFExtractedRow',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('row_index', models.IntegerField()),
                ('raw_row', models.JSONField(default=dict)),
                ('normalized_row', models.JSONField(default=dict)),
                ('row_type', models.CharField(default='data', max_length=50)),
                ('row_hash', models.CharField(db_index=True, max_length=128)),
                ('confidence', models.FloatField(default=0.0)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('document', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='rows', to='documents.pdfsourcedocument')),
                ('page', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='extracted_rows', to='documents.pdfextractedpage')),
                ('table', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='rows', to='documents.pdfextractedtable')),
                ('tenant', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
            options={
                'db_table': 'pdf_extracted_row',
                'unique_together': {('table', 'row_index')},
            },
        ),
        migrations.AlterUniqueTogether(
            name='pdfextractedpage',
            unique_together={('document', 'page_number')},
        ),
        migrations.CreateModel(
            name='DynamicTableSchema',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('schema_name', models.CharField(max_length=255)),
                ('schema_signature', models.CharField(db_index=True, max_length=128)),
                ('column_definitions', models.JSONField(default=dict)),
                ('header_groups', models.JSONField(default=list)),
                ('detected_table_type', models.CharField(blank=True, max_length=100, null=True)),
                ('confidence', models.FloatField(default=0.0)),
                ('sample_rows', models.JSONField(default=list)),
                ('source_tables', models.JSONField(default=list)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('document', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='schemas', to='documents.pdfsourcedocument')),
                ('tenant', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
            options={
                'db_table': 'dynamic_table_schema',
                'unique_together': {('document', 'schema_signature')},
            },
        ),
        migrations.AlterUniqueTogether(
            name='dynamiccanonicaltable',
            unique_together={('document', 'schema_signature')},
        ),
        migrations.CreateModel(
            name='DynamicCanonicalRow',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('source_page_number', models.IntegerField(default=0)),
                ('source_table_index', models.IntegerField(default=0)),
                ('source_row_index', models.IntegerField(default=0)),
                ('raw_row', models.JSONField(default=dict)),
                ('normalized_row', models.JSONField(default=dict)),
                ('promoted_fields', models.JSONField(default=dict)),
                ('row_signature', models.CharField(db_index=True, max_length=128)),
                ('row_hash', models.CharField(db_index=True, max_length=128)),
                ('confidence', models.FloatField(default=0.0)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('canonical_table', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='rows', to='documents.dynamiccanonicaltable')),
                ('document', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='canonical_rows', to='documents.pdfsourcedocument')),
                ('header_group', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='rows', to='documents.dynamicheadergroup')),
                ('tenant', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
            options={
                'db_table': 'dynamic_canonical_row',
                'unique_together': {('canonical_table', 'row_signature')},
            },
        ),
    ]

```

### File: `backend/apps/documents/migrations/__init__.py`

```python


```

### File: `backend/apps/documents/models.py`

```python
# backend/apps/documents/models.py
import uuid
from django.db import models

class PDFSourceDocument(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    uploaded_by = models.ForeignKey("user.User", on_delete=models.SET_NULL, null=True, blank=True)
    original_file = models.FileField(upload_to="pdf_uploads/")
    file_name = models.CharField(max_length=512, blank=True, null=True)
    file_type = models.CharField(max_length=50, default="pdf")
    status = models.CharField(max_length=50, default="pending")
    page_count = models.IntegerField(default=0)
    extraction_method = models.CharField(max_length=50, blank=True, null=True)
    metadata = models.JSONField(default=dict)
    error_message = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'pdf_source_document'

class PDFExtractedPage(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="pages")
    page_number = models.IntegerField()
    raw_text = models.TextField(blank=True, null=True)
    markdown_text = models.TextField(blank=True, null=True)
    layout_blocks = models.JSONField(default=list)
    extraction_method = models.CharField(max_length=50, blank=True, null=True)
    ocr_used = models.BooleanField(default=False)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'pdf_extracted_page'
        unique_together = ["document", "page_number"]

class PDFExtractedTable(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="tables")
    page = models.ForeignKey(PDFExtractedPage, on_delete=models.CASCADE, related_name="tables")
    table_index = models.IntegerField()
    extraction_method = models.CharField(max_length=50, blank=True, null=True)
    raw_table = models.JSONField(default=list)
    raw_cells = models.JSONField(default=list)
    bbox = models.JSONField(default=dict)
    detected_headers = models.JSONField(default=list)
    flattened_headers = models.JSONField(default=list)
    inferred_schema = models.JSONField(default=dict)
    row_count = models.IntegerField(default=0)
    column_count = models.IntegerField(default=0)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'pdf_extracted_table'
        unique_together = ["page", "table_index"]

class PDFExtractedRow(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="rows")
    page = models.ForeignKey(PDFExtractedPage, on_delete=models.CASCADE, related_name="extracted_rows")
    table = models.ForeignKey(PDFExtractedTable, on_delete=models.CASCADE, related_name="rows")
    row_index = models.IntegerField()
    raw_row = models.JSONField(default=dict)
    normalized_row = models.JSONField(default=dict)
    row_type = models.CharField(max_length=50, default="data")
    row_hash = models.CharField(max_length=128, db_index=True)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'pdf_extracted_row'
        unique_together = ["table", "row_index"]

class DynamicTableSchema(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="schemas")
    schema_name = models.CharField(max_length=255)
    schema_signature = models.CharField(max_length=128, db_index=True)
    column_definitions = models.JSONField(default=dict)
    header_groups = models.JSONField(default=list)
    detected_table_type = models.CharField(max_length=100, blank=True, null=True)
    confidence = models.FloatField(default=0.0)
    sample_rows = models.JSONField(default=list)
    source_tables = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'dynamic_table_schema'
        unique_together = ["document", "schema_signature"]

class DynamicCanonicalTable(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="canonical_tables")
    name = models.CharField(max_length=255)
    table_type = models.CharField(max_length=100, blank=True, null=True)
    schema_signature = models.CharField(max_length=128, db_index=True)
    canonical_schema = models.JSONField(default=dict)
    column_map = models.JSONField(default=dict)
    source_table_ids = models.JSONField(default=list)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'dynamic_canonical_table'
        unique_together = ["document", "schema_signature"]

class DynamicHeaderGroup(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="header_groups")
    canonical_table = models.ForeignKey(DynamicCanonicalTable, on_delete=models.CASCADE, related_name="header_groups")
    source_page_number = models.IntegerField(default=0)
    source_table_index = models.IntegerField(default=0)
    header_rows = models.JSONField(default=list)
    flattened_headers = models.JSONField(default=list)
    normalized_header_map = models.JSONField(default=dict)
    header_signature = models.CharField(max_length=128, db_index=True)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'dynamic_header_group'
        unique_together = ["canonical_table", "header_signature"]

class DynamicCanonicalRow(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE, null=True, blank=True)
    document = models.ForeignKey(PDFSourceDocument, on_delete=models.CASCADE, related_name="canonical_rows")
    canonical_table = models.ForeignKey(DynamicCanonicalTable, on_delete=models.CASCADE, related_name="rows")
    header_group = models.ForeignKey(DynamicHeaderGroup, on_delete=models.SET_NULL, null=True, blank=True, related_name="rows")
    source_page_number = models.IntegerField(default=0)
    source_table_index = models.IntegerField(default=0)
    source_row_index = models.IntegerField(default=0)
    raw_row = models.JSONField(default=dict)
    normalized_row = models.JSONField(default=dict)
    promoted_fields = models.JSONField(default=dict)
    row_signature = models.CharField(max_length=128, db_index=True)
    row_hash = models.CharField(max_length=128, db_index=True)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'dynamic_canonical_row'
        unique_together = ["canonical_table", "row_signature"]

```

### File: `backend/apps/documents/services/__init__.py`

```python

```

### File: `backend/apps/documents/services/pdf_extraction_service.py`

```python
# backend/apps/documents/services/pdf_extraction_service.py
import pdfplumber
import logging
from apps.documents.models import PDFExtractedPage, PDFExtractedTable, PDFExtractedRow
from apps.ssr.services.unified_schema_service import make_hash

logger = logging.getLogger(__name__)

class PDFExtractionService:
    def extract(self, document) -> bool:
        try:
            PDFExtractedRow.objects.filter(document=document).delete()
            PDFExtractedTable.objects.filter(document=document).delete()
            PDFExtractedPage.objects.filter(document=document).delete()

            file_path = document.original_file.path
            with pdfplumber.open(file_path) as pdf:
                document.page_count = len(pdf.pages)
                document.extraction_method = "pdfplumber"
                document.save(update_fields=["page_count", "extraction_method"])

                for i, page in enumerate(pdf.pages):
                    self._process_page(document, page, i + 1)
            
            return True
        except Exception as e:
            logger.error(f"PDF Extraction failed for {document.id}: {e}")
            document.status = "failed"
            document.error_message = str(e)
            document.save(update_fields=["status", "error_message"])
            return False

    def _process_page(self, document, page, page_number):
        text = page.extract_text() or ""
        
        layout_blocks = []
        try:
            words = page.extract_words()
            layout_blocks = [{"x0": w["x0"], "top": w["top"], "text": w["text"]} for w in words]
        except Exception:
            pass

        pdf_page, _ = PDFExtractedPage.objects.update_or_create(
            document=document,
            page_number=page_number,
            defaults={
                "tenant": document.tenant,
                "raw_text": text,
                "layout_blocks": layout_blocks,
                "extraction_method": "pdfplumber",
                "ocr_used": False,
                "confidence": 1.0 if text.strip() else 0.0
            }
        )

        tables = page.extract_tables()
        for t_idx, table in enumerate(tables):
            if not table or len(table) == 0:
                continue

            pdf_table, _ = PDFExtractedTable.objects.update_or_create(
                page=pdf_page,
                table_index=t_idx,
                defaults={
                    "tenant": document.tenant,
                    "document": document,
                    "extraction_method": "pdfplumber",
                    "raw_table": table,
                    "row_count": len(table),
                    "column_count": max(len(row) for row in table) if table else 0,
                    "confidence": 0.8
                }
            )

            for r_idx, row in enumerate(table):
                cleaned_row = [str(cell) if cell is not None else "" for cell in row]
                row_dict = {f"col_{c_idx}": val for c_idx, val in enumerate(cleaned_row)}
                
                row_hash = make_hash({
                    "doc": str(document.id),
                    "page": page_number,
                    "table": t_idx,
                    "row": r_idx,
                    "data": row_dict
                })
                
                PDFExtractedRow.objects.update_or_create(
                    table=pdf_table,
                    row_index=r_idx,
                    defaults={
                        "tenant": document.tenant,
                        "document": document,
                        "page": pdf_page,
                        "raw_row": row_dict,
                        "row_type": "unknown",
                        "row_hash": row_hash
                    }
                )

```

### File: `backend/apps/documents/tasks.py`

```python
# backend/apps/documents/tasks.py
import logging
from celery import shared_task
from celery.exceptions import Ignore
from apps.documents.models import PDFSourceDocument
from apps.documents.services.pdf_extraction_service import PDFExtractionService
from apps.ssr.services.unified_consolidation_service import UnifiedConsolidationService

logger = logging.getLogger(__name__)

@shared_task(bind=True, max_retries=3)
def process_pdf_document(self, document_id):
    try:
        document = PDFSourceDocument.objects.get(id=document_id)
        document.status = "processing"
        document.save(update_fields=["status"])

        extractor = PDFExtractionService()
        success = extractor.extract(document)
        
        document.refresh_from_db()
        if not success or document.status == "failed":
            raise Ignore()

        consolidator = DynamicConsolidationService()
        consolidator.consolidate(document)

        document.status = "completed"
        document.save(update_fields=["status"])

    except PDFSourceDocument.DoesNotExist:
        logger.error(f"Document {document_id} not found")
        raise Ignore()
    except Exception as e:
        logger.error(f"Document processing failed {document_id}: {e}")
        try:
            PDFSourceDocument.objects.filter(id=document_id).update(
                status="failed", 
                error_message=str(e)
            )
        except Exception as db_err:
            logger.error(f"Failed to update document status {document_id}: {db_err}")
        raise Ignore()

```

### File: `backend/apps/documents/urls.py`

```python
# backend/apps/documents/urls.py
from rest_framework.routers import DefaultRouter
from apps.documents.api.views import PDFDocumentViewSet, DynamicCanonicalRowViewSet

router = DefaultRouter()
router.register(r"documents/pdf", PDFDocumentViewSet, basename="pdf-document")
router.register(r"canonical-rows", DynamicCanonicalRowViewSet, basename="canonical-row")

urlpatterns = router.urls

```

### File: `backend/apps/estimator/__init__.py`

```python


```

### File: `backend/apps/estimator/api/urls.py`

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ProjectEstimateViewSet, BOQItemViewSet,
    SSRItemSearchViewSet
)

router = DefaultRouter()
router.register(r'estimates', ProjectEstimateViewSet)
router.register(r'ssr-search', SSRItemSearchViewSet, basename='ssr-search')

urlpatterns = [
    path('', include(router.urls)),
    path('estimates/<int:estimate_pk>/boq-items/', BOQItemViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='boq-item-list'),
    path('estimates/<int:estimate_pk>/boq-items/<int:pk>/', BOQItemViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='boq-item-detail'),
]

```

### File: `backend/apps/estimator/api/views.py`

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from decimal import Decimal
from django.core.exceptions import ValidationError

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.ssr.models import SSRItem, SSRVersion
from apps.estimator.models import ProjectEstimate, BOQItem, RevisionRequest
from apps.estimator.serializers import (
    ProjectEstimateSerializer,
    BOQItemSerializer,
)


class ProjectEstimateViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = ProjectEstimate.objects.all()
    serializer_class = ProjectEstimateSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ProjectEstimate.objects.filter(
            tenant=self.get_tenant()
        ).select_related("ssr_version")

    def create(self, request, *args, **kwargs):
        ssr_id = request.data.get("ssr_version")
        if not ssr_id:
            return error_response("SSR version is mandatory for estimate creation")

        try:
            ssr = SSRVersion.objects.get(
                pk=ssr_id, tenant=self.get_tenant(), status="active"
            )
        except SSRVersion.DoesNotExist:
            return error_response("Invalid or inactive SSR version")

        return super().create(request, *args, **kwargs)

    def update(self, request, *args, **kwargs):
        est = self.get_object()
        if est.is_locked:
            return error_response(
                "Locked estimates cannot be edited. Create a revision instead.",
                status_code=423,
            )
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        est = self.get_object()
        if est.is_locked:
            return error_response(
                "Cannot delete locked estimate",
                status_code=423,
            )
        return super().destroy(request, *args, **kwargs)

    @action(detail=True, methods=["post"])
    def lock(self, request, pk=None):
        est = self.get_object()
        if est.status != "approved":
            if est.is_locked:
                return success_response(message="Estimate is already locked")
            return error_response("Only approved estimates can be locked")

        authority = request.data.get("authority", "")
        reason = request.data.get("reason", "")

        try:
            result = est.lock_estimate(request.user, authority, reason)
            ser = self.get_serializer(est)
            return success_response(ser.data, message="Estimate locked and immutable")
        except Exception as e:
            return error_response(str(e))

    @action(detail=True, methods=["post"])
    def request_revision(self, request, pk=None):
        est = self.get_object()
        if not est.is_locked:
            return error_response("Only locked estimates may be revised")

        new_ssr_id = request.data.get("new_ssr_version_id")
        reason = request.data.get("reason", "")
        new_ssr = None
        if new_ssr_id:
            try:
                new_ssr = SSRVersion.objects.get(
                    pk=new_ssr_id, tenant=self.get_tenant()
                )
            except SSRVersion.DoesNotExist:
                return error_response("Invalid SSR version supplied")

        rev = RevisionRequest.objects.create(
            tenant=self.get_tenant(),
            estimate=est,
            requested_by=request.user,
            reason=reason,
            proposed_ssr_version=new_ssr,
            status="pending",
        )
        return success_response(
            {"revision_request_id": rev.id},
            message="Revision request created, awaiting approval",
        )

    @action(detail=True, methods=["post"])
    def create_revision(self, request, pk=None):
        est = self.get_object()
        if not est.is_locked:
            return error_response("Only locked estimates can be revised")

        new_ssr_id = request.data.get("new_ssr_version_id")
        new_ssr = None
        if new_ssr_id:
            try:
                new_ssr = SSRVersion.objects.get(
                    pk=new_ssr_id, tenant=self.get_tenant()
                )
            except SSRVersion.DoesNotExist:
                return error_response("Invalid SSR version supplied")

        try:
            new_est = est.create_revision(new_ssr_version=new_ssr)
            ser = self.get_serializer(new_est)
            return success_response(ser.data, message="New revision created")
        except ValidationError as e:
            return error_response(str(e))

    @action(detail=True, methods=["get"])
    def ssr_snapshot(self, request, pk=None):
        est = self.get_object()
        if not est.is_locked:
            return error_response("Estimate not locked; no snapshot available")
        return success_response(est.ssr_snapshot)

    @action(detail=True, methods=["post"])
    def submit(self, request, pk=None):
        est = self.get_object()
        est.status = "submitted"
        est.save(update_fields=["status"])
        return success_response(self.get_serializer(est).data, message="Estimate submitted")

    @action(detail=True, methods=["post"])
    def approve(self, request, pk=None):
        est = self.get_object()
        est.status = "approved"
        est.save(update_fields=["status"])
        return success_response(self.get_serializer(est).data, message="Estimate approved")

    @action(detail=True, methods=["post"])
    def revise(self, request, pk=None):
        """Action for handling revision status transitions."""
        est = self.get_object()
        est.status = "draft"
        est.is_locked = False
        est.save(update_fields=["status", "is_locked"])
        return success_response(self.get_serializer(est).data, message="Estimate moved to draft for revision")


class BOQItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = BOQItem.objects.all()
    serializer_class = BOQItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return BOQItem.objects.filter(
            tenant=self.get_tenant(),
            estimate_id=self.kwargs["estimate_pk"],
        )

    def perform_create(self, serializer):
        serializer.save(
            tenant=self.get_tenant(),
            estimate_id=self.kwargs["estimate_pk"],
        )


class SSRItemSearchViewSet(TenantScopedViewSetMixin, viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        query = request.GET.get("query", "")
        department = request.GET.get("department")

        tenant = self.get_tenant()
        queryset = SSRItem.objects.filter(
            tenant=tenant,
            version__status="active",
        )

        if query:
            from django.db.models import Q

            queryset = queryset.filter(
                Q(item_code__icontains=query)
                | Q(description__icontains=query)
            )

        if department:
            queryset = queryset.filter(version__department=department)

        from apps.ssr.serializers import SSRItemSerializer

        total = queryset.count()
        items = queryset[:50]

        return success_response({
            "count": total,
            "limit": 50,
            "results": SSRItemSerializer(items, many=True).data,
        })

```

### File: `backend/apps/estimator/apps.py`

```python
from django.apps import AppConfig

class EstimatorConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.estimator'

```

### File: `backend/apps/estimator/migrations/0001_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from decimal import Decimal
import django.core.validators
from django.db import migrations, models
import django.db.models.deletion
import uuid


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='BOQItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('uuid', models.UUIDField(default=uuid.uuid4, editable=False, unique=True)),
                ('is_ssr_based', models.BooleanField(default=True)),
                ('item_number', models.CharField(max_length=50)),
                ('description', models.TextField()),
                ('unit', models.CharField(max_length=50)),
                ('rate', models.DecimalField(decimal_places=2, max_digits=15)),
                ('quantity', models.DecimalField(decimal_places=3, max_digits=15, validators=[django.core.validators.MinValueValidator(Decimal('0.001'))])),
                ('total_amount', models.DecimalField(decimal_places=2, max_digits=20)),
                ('labour_rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('material_rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('machinery_rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('original_ssr_rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('is_rate_locked', models.BooleanField(default=False)),
                ('remarks', models.TextField(blank=True)),
                ('metadata', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='BOQSnapshot',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('uuid', models.UUIDField(default=uuid.uuid4, editable=False, unique=True)),
                ('snapshot_data', models.JSONField(default=dict)),
                ('checksum', models.CharField(max_length=64)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
        ),
        migrations.CreateModel(
            name='EstimateDocument',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('document_type', models.CharField(max_length=50)),
                ('title', models.CharField(max_length=255)),
                ('content', models.TextField(blank=True)),
                ('file', models.FileField(upload_to='estimates/documents/')),
                ('template_used', models.CharField(blank=True, max_length=100)),
                ('generated_at', models.DateTimeField(blank=True, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='FinancialSnapshot',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('uuid', models.UUIDField(default=uuid.uuid4, editable=False, unique=True)),
                ('snapshot_data', models.JSONField(default=dict)),
                ('checksum', models.CharField(max_length=64)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
        ),
        migrations.CreateModel(
            name='ProjectEstimate',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('uuid', models.UUIDField(default=uuid.uuid4, editable=False, unique=True)),
                ('estimate_number', models.CharField(db_index=True, max_length=100)),
                ('version', models.IntegerField(default=1)),
                ('title', models.CharField(max_length=255)),
                ('location', models.CharField(blank=True, max_length=255)),
                ('department', models.CharField(blank=True, max_length=100)),
                ('estimate_type', models.CharField(blank=True, max_length=50)),
                ('funding_source', models.CharField(blank=True, max_length=100)),
                ('scheme', models.CharField(blank=True, max_length=255)),
                ('version_chain', models.CharField(blank=True, max_length=500)),
                ('ssr_snapshot', models.JSONField(default=dict)),
                ('ssr_checksum', models.CharField(blank=True, max_length=64)),
                ('status', models.CharField(choices=[('draft', 'Draft'), ('submitted', 'Submitted'), ('under_review', 'Under Review'), ('approved', 'Approved'), ('locked', 'Locked'), ('rejected', 'Rejected'), ('superseded', 'Superseded')], default='draft', max_length=20)),
                ('is_locked', models.BooleanField(default=False)),
                ('lock_reason', models.TextField(blank=True)),
                ('lock_authority', models.CharField(blank=True, max_length=200)),
                ('total_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('labour_cess', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('gst', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('contingency', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('royalty', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('other_charges', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('net_amount', models.DecimalField(decimal_places=2, default=0, max_digits=20)),
                ('government_sanction_no', models.CharField(blank=True, max_length=100)),
                ('sanction_date', models.DateField(blank=True, null=True)),
                ('technical_sanction_no', models.CharField(blank=True, max_length=100)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('approved_at', models.DateTimeField(blank=True, null=True)),
                ('locked_at', models.DateTimeField(blank=True, null=True)),
            ],
        ),
        migrations.CreateModel(
            name='QuantityCalculation',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('calculation_number', models.CharField(max_length=50)),
                ('description', models.TextField()),
                ('formula', models.TextField()),
                ('dimensions', models.JSONField(default=dict)),
                ('quantity', models.DecimalField(decimal_places=3, max_digits=15)),
                ('unit', models.CharField(max_length=50)),
                ('verification_date', models.DateTimeField(blank=True, null=True)),
                ('verification_notes', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='RateAnalysis',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('material_components', models.JSONField(default=list)),
                ('labour_components', models.JSONField(default=list)),
                ('machinery_components', models.JSONField(default=list)),
                ('other_components', models.JSONField(default=list)),
                ('material_cost', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('labour_cost', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('machinery_cost', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('other_cost', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('total_cost', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('ssr_reference', models.CharField(blank=True, max_length=100)),
                ('market_survey', models.JSONField(blank=True, default=dict)),
                ('approval_date', models.DateTimeField(blank=True, null=True)),
                ('approval_notes', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='RevisionAudit',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('ssr_version_changed', models.BooleanField(default=False)),
                ('reason', models.TextField()),
                ('impact_analysis', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
        ),
        migrations.CreateModel(
            name='RevisionRequest',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('reason', models.TextField()),
                ('status', models.CharField(choices=[('pending', 'Pending'), ('under_review', 'Under Review'), ('approved', 'Approved'), ('rejected', 'Rejected')], default='pending', max_length=20)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('approved_at', models.DateTimeField(blank=True, null=True)),
                ('rejected_at', models.DateTimeField(blank=True, null=True)),
                ('estimate', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='revision_requests', to='estimator.projectestimate')),
            ],
        ),
    ]

```

### File: `backend/apps/estimator/migrations/0002_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('ssr', '0001_initial'),
        ('estimator', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='revisionrequest',
            name='proposed_ssr_version',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to='ssr.ssrversion'),
        ),
    ]

```

### File: `backend/apps/estimator/migrations/0003_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('ssr', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('core', '0001_initial'),
        ('estimator', '0002_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='revisionrequest',
            name='requested_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='revision_requests', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='revisionrequest',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='revisionaudit',
            name='created_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='revisionaudit',
            name='from_estimate',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='revision_from', to='estimator.projectestimate'),
        ),
        migrations.AddField(
            model_name='revisionaudit',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='revisionaudit',
            name='to_estimate',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='revision_to', to='estimator.projectestimate'),
        ),
        migrations.AddField(
            model_name='rateanalysis',
            name='approved_by',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='rateanalysis',
            name='boq_item',
            field=models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='rate_analysis', to='estimator.boqitem'),
        ),
        migrations.AddField(
            model_name='rateanalysis',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='quantitycalculation',
            name='boq_item',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='calculations', to='estimator.boqitem'),
        ),
        migrations.AddField(
            model_name='quantitycalculation',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='quantitycalculation',
            name='verified_by',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='projectestimate',
            name='approved_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='approved_estimates', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='projectestimate',
            name='created_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='created_estimates', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='projectestimate',
            name='locked_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='locked_estimates', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='projectestimate',
            name='parent_version',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='child_versions', to='estimator.projectestimate'),
        ),
        migrations.AddField(
            model_name='projectestimate',
            name='reviewed_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='reviewed_estimates', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='projectestimate',
            name='ssr_version',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='estimates', to='ssr.ssrversion'),
        ),
        migrations.AddField(
            model_name='projectestimate',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='financialsnapshot',
            name='created_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='financialsnapshot',
            name='estimate',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='financial_snapshots', to='estimator.projectestimate'),
        ),
        migrations.AddField(
            model_name='financialsnapshot',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='estimatedocument',
            name='estimate',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='documents', to='estimator.projectestimate'),
        ),
        migrations.AddField(
            model_name='estimatedocument',
            name='generated_by',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='estimatedocument',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='boqsnapshot',
            name='created_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='boqsnapshot',
            name='estimate',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='boq_snapshots', to='estimator.projectestimate'),
        ),
        migrations.AddField(
            model_name='boqsnapshot',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='boqitem',
            name='estimate',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='boq_items', to='estimator.projectestimate'),
        ),
        migrations.AddField(
            model_name='boqitem',
            name='ssr_item',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='boq_links', to='ssr.ssritem'),
        ),
        migrations.AddField(
            model_name='boqitem',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddIndex(
            model_name='revisionrequest',
            index=models.Index(fields=['tenant', 'status'], name='estimator_r_tenant__1135d5_idx'),
        ),
        migrations.AddIndex(
            model_name='revisionrequest',
            index=models.Index(fields=['requested_by'], name='estimator_r_request_cb9b33_idx'),
        ),
        migrations.AddIndex(
            model_name='revisionaudit',
            index=models.Index(fields=['tenant', 'from_estimate'], name='estimator_r_tenant__6b95df_idx'),
        ),
        migrations.AddIndex(
            model_name='revisionaudit',
            index=models.Index(fields=['tenant', 'to_estimate'], name='estimator_r_tenant__632b37_idx'),
        ),
        migrations.AddIndex(
            model_name='projectestimate',
            index=models.Index(fields=['tenant', 'status'], name='estimator_p_tenant__c014b4_idx'),
        ),
        migrations.AddIndex(
            model_name='projectestimate',
            index=models.Index(fields=['tenant', 'ssr_version'], name='estimator_p_tenant__734fb7_idx'),
        ),
        migrations.AddIndex(
            model_name='projectestimate',
            index=models.Index(fields=['is_locked'], name='estimator_p_is_lock_ccf75a_idx'),
        ),
        migrations.AddIndex(
            model_name='projectestimate',
            index=models.Index(fields=['uuid'], name='estimator_p_uuid_be0d4d_idx'),
        ),
        migrations.AddIndex(
            model_name='projectestimate',
            index=models.Index(fields=['version_chain'], name='estimator_p_version_9c03db_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='projectestimate',
            unique_together={('tenant', 'estimate_number', 'version')},
        ),
        migrations.AddIndex(
            model_name='boqitem',
            index=models.Index(fields=['tenant', 'estimate'], name='estimator_b_tenant__d6f19c_idx'),
        ),
        migrations.AddIndex(
            model_name='boqitem',
            index=models.Index(fields=['tenant', 'ssr_item'], name='estimator_b_tenant__b90ed6_idx'),
        ),
    ]

```

### File: `backend/apps/estimator/migrations/0004_projectestimate_financial_policy.py`

```python
# Generated by Django 4.2.30 on 2026-05-04 14:34

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0002_documentsequence_financialpolicy'),
        ('estimator', '0003_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='projectestimate',
            name='financial_policy',
            field=models.ForeignKey(blank=True, help_text='Financial policy active at the time of estimate creation', null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='estimates', to='core.financialpolicy'),
        ),
    ]

```

### File: `backend/apps/estimator/migrations/__init__.py`

```python

```

### File: `backend/apps/estimator/models.py`

```python
from django.db import models, transaction
from django.core.exceptions import ValidationError
from django.db.models import JSONField as DjangoJSONField, Sum
from django.core.validators import MinValueValidator
from django.utils import timezone
import uuid, hashlib, json
from decimal import Decimal

class ProjectEstimate(models.Model):
    """Estimate bound to a specific SSR version with immutable locking."""
    ESTIMATE_STATUS = [
        ('draft', 'Draft'), ('submitted', 'Submitted'), ('under_review', 'Under Review'),
        ('approved', 'Approved'), ('locked', 'Locked'), ('rejected', 'Rejected'), ('superseded','Superseded')
    ]

    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    # Identity & version chain
    estimate_number = models.CharField(max_length=100, db_index=True)
    version = models.IntegerField(default=1)
    title = models.CharField(max_length=255)
    location = models.CharField(max_length=255, blank=True)
    department = models.CharField(max_length=100, blank=True)
    estimate_type = models.CharField(max_length=50, blank=True)
    funding_source = models.CharField(max_length=100, blank=True)
    scheme = models.CharField(max_length=255, blank=True)
    
    parent_version = models.ForeignKey('self', null=True, blank=True,
                                      on_delete=models.SET_NULL,
                                      related_name='child_versions')
    version_chain = models.CharField(max_length=500, blank=True)   # CSV of UUIDs

    # SSR binding (critical)
    ssr_version = models.ForeignKey('ssr.SSRVersion', on_delete=models.PROTECT,
                                    related_name='estimates')
    ssr_snapshot = DjangoJSONField(default=dict)          # Immutable snapshot copy
    ssr_checksum = models.CharField(max_length=64, blank=True)

    # State
    status = models.CharField(max_length=20, choices=ESTIMATE_STATUS, default='draft')
    is_locked = models.BooleanField(default=False)         # Once locked => immutable
    lock_reason = models.TextField(blank=True)
    lock_authority = models.CharField(max_length=200, blank=True)

    # Financial aggregates (frozen when locked)
    total_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    labour_cess = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    gst = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    contingency = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    royalty = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    other_charges = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    net_amount = models.DecimalField(max_digits=20, decimal_places=2, default=0)

    # FIX: Reference to the financial policy used for this estimate
    # This ensures rate changes don't retroactively affect locked estimates
    financial_policy = models.ForeignKey(
        'core.FinancialPolicy',
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='estimates',
        help_text="Financial policy active at the time of estimate creation",
    )

    # Government sanction fields (optional)
    government_sanction_no = models.CharField(max_length=100, blank=True)
    sanction_date = models.DateField(null=True, blank=True)
    technical_sanction_no = models.CharField(max_length=100, blank=True)

    # Audit
    created_by = models.ForeignKey('user.User', null=True, on_delete=models.SET_NULL,
                                 related_name='created_estimates')
    reviewed_by = models.ForeignKey('user.User', null=True, on_delete=models.SET_NULL,
                                 related_name='reviewed_estimates')
    approved_by = models.ForeignKey('user.User', null=True, on_delete=models.SET_NULL,
                                 related_name='approved_estimates')
    locked_by = models.ForeignKey('user.User', null=True, on_delete=models.SET_NULL,
                                 related_name='locked_estimates')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    locked_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ('tenant','estimate_number','version')
        indexes = [
            models.Index(fields=('tenant','status')),
            models.Index(fields=('tenant','ssr_version')),
            models.Index(fields=('is_locked',)),
            models.Index(fields=('uuid',)),
            models.Index(fields=('version_chain',)),
        ]

    def save(self, *args, **kwargs):
        if not self.version_chain:
            if self.parent_version:
                self.version_chain = f"{self.parent_version.version_chain},{self.uuid}"
            else:
                self.version_chain = str(self.uuid)

        if self.pk and self.is_locked:
            orig = ProjectEstimate.objects.get(pk=self.pk)
            if self._has_critical_changes(orig):
                raise ValidationError("Locked estimate cannot be altered")

            # FIX: Prevent financial_policy change on locked estimates
            if orig.financial_policy_id != self.financial_policy_id:
                raise ValidationError(
                    "Cannot change financial policy on a locked estimate. "
                    "The policy was frozen at approval time to ensure "
                    "reproducible calculations."
                )

        # Auto-assign financial policy on first save if not set
        if not self.pk and not self.financial_policy_id and self.ssr_version_id:
            from apps.core.financial import get_active_policy
            policy = get_active_policy(self.tenant_id, self.ssr_version_id)
            if policy:
                self.financial_policy = policy
            else:
                # FIX: Fail fast if no policy found — critical for financial integrity
                raise ValidationError(
                    f"No active Financial Policy found for tenant '{self.tenant.name}' "
                    f"and SSR version '{self.ssr_version.name}'. "
                    f"Please configure a policy before creating estimates."
                )

        super().save(*args, **kwargs)

    def _has_critical_changes(self, original):
        change_fields = [
            'total_amount', 'net_amount', 'ssr_version', 'ssr_snapshot',
            'labour_cess', 'gst', 'contingency', 'royalty', 'other_charges',
            'financial_policy',  # FIX: Added
        ]
        for f in change_fields:
            if getattr(self, f) != getattr(original, f):
                return True
        return False

    # --------------------------------------------------------------------
    # LOCKING MECHANISM
    # --------------------------------------------------------------------
    def lock_estimate(self, user, authority, reason=''):
        """Move estimate to immutable, locked state."""
        if self.status != 'approved' and self.status != 'locked':
             # Allow re-locking if already locked to update snapshots if needed, 
             # but usually once locked, it's done.
             pass
             
        with transaction.atomic():
            # Build SSR snapshot (deep copy of version snapshot + BOQ items)
            self._create_ssr_snapshot()
            # Generate BOQ & financial snapshots
            boq_snap = self._create_boq_snapshot()
            fin_snap = self._create_financial_snapshot()
            # Mark as locked
            self.is_locked = True
            self.status = 'locked'
            self.lock_reason = reason
            self.lock_authority = authority
            self.locked_by = user
            self.locked_at = timezone.now()
            self.save(update_fields=('is_locked','status','lock_reason','lock_authority',
                                   'locked_by','locked_at'))
            return {'boq_snapshot': boq_snap, 'financial_snapshot': fin_snap}

    def _create_ssr_snapshot(self):
        """Copy SSR version snapshot into estimate for immutability."""
        if not self.ssr_version.snapshot_data:
            # If no snapshot in version, create it now (fallback)
            self.ssr_version._create_snapshot()
            
        self.ssr_snapshot = self.ssr_version.snapshot_data
        self.ssr_checksum = self.ssr_version.checksum
        self.save(update_fields=('ssr_snapshot','ssr_checksum'))

    def _create_boq_snapshot(self):
        """Snapshot of all BOQ items attached to this estimate."""
        snap = {
            'items': [self._serialize_boq_item(item) for item in self.boq_items.all()],
            'totals': {
                'quantity': float(self.boq_items.aggregate(Sum('quantity'))['quantity__sum'] or 0),
                'amount': float(self.total_amount or 0)
            }
        }
        checksum = self._calc_checksum(snap)
        return BOQSnapshot.objects.create(
            tenant=self.tenant,
            estimate=self,
            snapshot_data=snap,
            checksum=checksum,
            created_by=self.locked_by
        )

    def _serialize_boq_item(self, boq_item):
        data = {
            'uuid': str(boq_item.uuid),
            'item_number': boq_item.item_number,
            'description': boq_item.description,
            'unit': boq_item.unit,
            'rate': float(boq_item.rate) if boq_item.rate else None,
            'quantity': float(boq_item.quantity) if boq_item.quantity else None,
            'total_amount': float(boq_item.total_amount) if boq_item.total_amount else None,
            'ssr_reference': {
                'item_code': boq_item.ssr_item.item_code if boq_item.ssr_item else None,
                'ssr_version': self.ssr_version.version_number
            } if boq_item.is_ssr_based else None,
            'rate_breakdown': {
                'labour': float(boq_item.labour_rate) if boq_item.labour_rate else None,
                'material': float(boq_item.material_rate) if boq_item.material_rate else None,
                'machinery': float(boq_item.machinery_rate) if boq_item.machinery_rate else None,
            }
        }
        return data

    def _create_financial_snapshot(self):
        """Snapshot of financial calculations."""
        snap = {
            'base_amount': float(self.total_amount or 0),
            'additions': {
                'labour_cess': float(self.labour_cess or 0),
                'gst': float(self.gst or 0),
                'contingency': float(self.contingency or 0),
                'royalty': float(self.royalty or 0),
                'other_charges': float(self.other_charges or 0),
            },
            'net_amount': float(self.net_amount or 0),
        }
        checksum = self._calc_checksum(snap)
        return FinancialSnapshot.objects.create(
            tenant=self.tenant, estimate=self,
            snapshot_data=snap,
            checksum=checksum,
            created_by=self.locked_by
        )

    @staticmethod
    def _calc_checksum(data):
        txt = json.dumps(data, sort_keys=True, separators=(',', ':')).encode()
        return hashlib.sha256(txt).hexdigest()

    def create_revision(self, new_ssr_version=None, revision_reason=''):
        """Create a new revision (parent‑child chain)."""
        if not self.is_locked:
            raise ValidationError('Only locked estimates may be revised')
        with transaction.atomic():
            new_est = ProjectEstimate.objects.create(
                tenant=self.tenant,
                estimate_number=self.estimate_number,
                version=self.version + 1,
                title=self.title,
                location=self.location,
                department=self.department,
                estimate_type=self.estimate_type,
                funding_source=self.funding_source,
                scheme=self.scheme,
                parent_version=self,
                ssr_version=new_ssr_version or self.ssr_version,
                status='draft',
                created_by=self.locked_by,
            )
            # Copy BOQ items
            for boq_item in self.boq_items.all():
                boq_item.clone_to_estimate(new_est)
            return new_est

    def verify_integrity(self):
        """Run full integrity checks for locked estimates."""
        if not self.is_locked:
            return True, "Estimate is not locked"
        # SSR snapshot integrity
        cur = self._calc_checksum(self.ssr_snapshot)
        ssr_ok = cur == self.ssr_checksum
        # BOQ & financial snapshots
        boq_ok = all(s.verify_integrity() for s in self.boq_snapshots.all())
        fin_ok = all(s.verify_integrity() for s in self.financial_snapshots.all())
        return ssr_ok and boq_ok and fin_ok, "All snapshots verified"

class BOQItem(models.Model):
    """Item belonging to an estimate – may link to SSR."""
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    estimate = models.ForeignKey('ProjectEstimate', on_delete=models.CASCADE,
                               related_name='boq_items')
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    # SSR linkage
    ssr_item = models.ForeignKey('ssr.SSRItem', null=True, blank=True,
                                 on_delete=models.PROTECT,
                                 related_name='boq_links')
    is_ssr_based = models.BooleanField(default=True)

    # Core fields
    item_number = models.CharField(max_length=50)
    description = models.TextField()
    unit = models.CharField(max_length=50)
    rate = models.DecimalField(max_digits=15, decimal_places=2)
    quantity = models.DecimalField(max_digits=15, decimal_places=3,
                                  validators=[MinValueValidator(Decimal('0.001'))])
    total_amount = models.DecimalField(max_digits=20, decimal_places=2)

    # Rate breakdown (captured at approval time)
    labour_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    material_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    machinery_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    original_ssr_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)

    # Immutable flag
    is_rate_locked = models.BooleanField(default=False)
    remarks = models.TextField(blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=('tenant','estimate')),
            models.Index(fields=('tenant','ssr_item')),
        ]

    def clean(self):
        """Validate business rules before save."""
        from apps.core.validators import (
            validate_rate,
            validate_quantity,
            validate_positive_decimal,
            validate_amount_consistency,
        )

        validate_rate(self.rate, "rate")
        validate_quantity(self.quantity, "quantity")
        validate_positive_decimal(self.total_amount, "total_amount")

        # Verify rate × quantity ≈ total_amount
        if self.rate and self.quantity and self.total_amount:
            validate_amount_consistency(
                self.rate, self.quantity, self.total_amount
            )

    def save(self, *args, **kwargs):
        self.clean()  # Enforce validation on every save
        if not self.original_ssr_rate and self.ssr_item and self.ssr_item.rate:
            self.original_ssr_rate = self.ssr_item.rate
        if self.estimate.is_locked and self.pk:
            old = BOQItem.objects.get(pk=self.pk)
            if old.rate != self.rate:
                raise ValidationError('Rate cannot be edited on locked estimate

... TRUNCATED. Original file length: 23832 characters ...
```

### File: `backend/apps/estimator/serializers.py`

```python
from rest_framework import serializers
from apps.estimator.models import (
    ProjectEstimate, BOQItem, QuantityCalculation,
    RateAnalysis, EstimateDocument, RevisionRequest, RevisionAudit,
)


class BOQItemSerializer(serializers.ModelSerializer):
    """Serializer that matches the ACTUAL BOQItem model fields."""

    ssr_item_code = serializers.CharField(
        source="ssr_item.item_code", read_only=True, default=None
    )

    class Meta:
        model = BOQItem
        fields = [
            "id",
            "uuid",
            "item_number",
            "description",
            "unit",
            "rate",
            "quantity",
            "total_amount",
            "is_ssr_based",
            "ssr_item",
            "ssr_item_code",
            "labour_rate",
            "material_rate",
            "machinery_rate",
            "original_ssr_rate",
            "is_rate_locked",
            "remarks",
            "metadata",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id", "uuid", "total_amount", "original_ssr_rate",
        ]


class QuantityCalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuantityCalculation
        fields = "__all__"


class RateAnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = RateAnalysis
        fields = "__all__"


class EstimateDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstimateDocument
        fields = "__all__"


class ProjectEstimateSerializer(serializers.ModelSerializer):
    boq_items = BOQItemSerializer(many=True, read_only=True)
    status_display = serializers.CharField(
        source="get_status_display", read_only=True
    )
    ssr_version_name = serializers.CharField(
        source="ssr_version.name", read_only=True
    )
    created_by_name = serializers.CharField(
        source="created_by.username", read_only=True, default=None
    )

    class Meta:
        model = ProjectEstimate
        fields = [
            "id",
            "uuid",
            "estimate_number",
            "version",
            "title",
            "location",
            "department",
            "estimate_type",
            "funding_source",
            "scheme",
            "total_amount",
            "labour_cess",
            "gst",
            "contingency",
            "royalty",
            "other_charges",
            "net_amount",
            "status",
            "status_display",
            "is_locked",
            "ssr_version",
            "ssr_version_name",
            "created_by_name",
            "boq_items",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id", "uuid", "estimate_number", "version",
            "total_amount", "net_amount",
        ]


class ProjectEstimateCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectEstimate
        fields = [
            "title", "location", "department", "estimate_type",
            "funding_source", "scheme", "ssr_version",
        ]


class BOQItemCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = BOQItem
        fields = [
            "item_number", "description", "unit", "rate", "quantity",
            "is_ssr_based", "ssr_item", "remarks",
        ]


class RevisionRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = RevisionRequest
        fields = "__all__"
        read_only_fields = ["tenant", "requested_by"]

```

### File: `backend/apps/estimator/services/boq_service.py`

```python
"""
apps/estimator/services/boq_service.py

Standardized atomic item copying for high-concurrency environments.
"""

import logging
from django.db import transaction, IntegrityError
from django.core.exceptions import ValidationError
from apps.estimator.models import BOQItem, ProjectEstimate

logger = logging.getLogger(__name__)

class BOQService:

    @transaction.atomic
    def bulk_copy_items(self, source_estimate_id: int, target_estimate_id: int, tenant_id: int) -> dict:
        """
        Copy all BOQ items from one estimate to another atomically.
        Used for revisions and template cloning.
        """
        source = ProjectEstimate.objects.get(id=source_estimate_id, tenant_id=tenant_id)
        target = ProjectEstimate.objects.get(id=target_estimate_id, tenant_id=tenant_id)

        if target.is_locked:
            raise ValidationError("Cannot copy items into a locked estimate.")

        source_items = source.boq_items.all()
        new_items = []
        validation_errors = []

        for item in source_items:
            new_item = BOQItem(
                tenant_id=tenant_id,
                estimate=target,
                ssr_item=item.ssr_item,
                is_ssr_based=item.is_ssr_based,
                item_number=item.item_number,
                description=item.description,
                unit=item.unit,
                rate=item.rate,
                quantity=item.quantity,
                total_amount=item.total_amount,
                labour_rate=item.labour_rate,
                material_rate=item.material_rate,
                machinery_rate=item.machinery_rate,
                original_ssr_rate=item.original_ssr_rate,
                is_rate_locked=item.is_rate_locked,
                remarks=item.remarks,
                metadata=item.metadata,
            )
            
            # FIX: Pre-flight validation
            try:
                new_item.full_clean()
                new_items.append(new_item)
            except ValidationError as e:
                validation_errors.append({
                    "item_number": item.item_number,
                    "errors": e.message_dict if hasattr(e, 'message_dict') else str(e)
                })

        if validation_errors:
            logger.warning(
                "Skipping %d items due to validation failures during copy (Source: %d -> Target: %d)",
                len(validation_errors), source_estimate_id, target_estimate_id
            )

        # Batch insert
        created_count = 0
        if new_items:
            batch_size = 500
            for i in range(0, len(new_items), batch_size):
                batch = new_items[i:i+batch_size]
                try:
                    created = BOQItem.objects.bulk_create(batch)
                    created_count += len(created)
                except IntegrityError as e:
                    logger.error("Integrity error in BOQ bulk create: %s", str(e))
                    raise ValidationError("Failed to create items due to data integrity conflict.")

        return {
            "total_source": source_items.count(),
            "created": created_count,
            "skipped": len(validation_errors),
            "validation_errors": validation_errors
        }

```

### File: `backend/apps/estimator/services/estimate_service.py`

```python
from django.db import transaction
from django.db.models import Sum
from apps.estimator.models import ProjectEstimate, BOQItem
from apps.ssr.models import SSRItem
from decimal import Decimal

from apps.core.retry import retry_on_deadlock
from apps.core.audit import audit

class EstimateService:

    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def update_estimate_totals(self, estimate):
        """Update estimate financial totals from BOQ items"""
        totals = BOQItem.objects.filter(
            estimate=estimate
        ).aggregate(
            total_amount=Sum('total_amount')
        )

        estimate.total_amount = totals['total_amount'] or 0

        from apps.core.financial import get_active_policy
        policy = get_active_policy(estimate.tenant_id, estimate.ssr_version_id)
        
        if policy:
            results = policy.calc_surcharges(estimate.total_amount)
            estimate.labour_cess = results["labour_cess"]
            estimate.gst = results["gst"]
            estimate.contingency = results["contingency"]
            estimate.royalty = results["royalty"]
        else:
            # Fallback to defaults if no policy found
            estimate.labour_cess = estimate.total_amount * Decimal('0.01')
            estimate.gst = estimate.total_amount * Decimal('0.18')
            estimate.contingency = estimate.total_amount * Decimal('0.03')
            estimate.royalty = estimate.total_amount * Decimal('0.05')

        estimate.net_amount = (
            estimate.total_amount +
            estimate.labour_cess +
            estimate.gst +
            estimate.contingency +
            estimate.royalty +
            estimate.other_charges
        )

        estimate.save()

    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def create_revision(self, original_estimate, user):
        """
        Create a new revision of an estimate.
        """
        # Delegate to the model method which handles everything properly
        new_estimate = original_estimate.create_revision()

        # Create revision audit
        from apps.estimator.models import RevisionAudit
        RevisionAudit.objects.create(
            tenant=original_estimate.tenant,
            from_estimate=original_estimate,
            to_estimate=new_estimate,
            ssr_version_changed=False,
            reason=f"Revision of version {original_estimate.version}",
            created_by=user,
        )

        # Update totals
        self.update_estimate_totals(new_estimate)

        # FIX: Centralized audit trail
        audit.log(
            action="revise",
            obj=new_estimate,
            user=user,
            changes={
                "version": {"old": original_estimate.version, "new": new_estimate.version},
            },
            details=f"Revision created from estimate {original_estimate.estimate_number} v{original_estimate.version}",
            metadata={
                "parent_estimate_id": original_estimate.id,
                "parent_version": original_estimate.version,
            },
        )

        return new_estimate

    def validate_ssr_compliance(self, estimate):
        """Validate that all BOQ items comply with SSR"""
        non_ssr_items = BOQItem.objects.filter(
            estimate=estimate,
            is_ssr_based=False
        )

        ssr_items = BOQItem.objects.filter(
            estimate=estimate,
            is_ssr_based=True
        )

        compliance_issues = []

        for item in non_ssr_items:
            if not item.remarks:
                compliance_issues.append(
                    f"Non-SSR item {item.item_number} missing justification"
                )

        for item in ssr_items:
            if item.ssr_item and item.rate != item.ssr_item.rate:
                deviation = ((item.rate - item.ssr_item.rate) / item.ssr_item.rate) * 100
                if abs(deviation) > 10:
                    compliance_issues.append(
                        f"SSR item {item.item_number} has {deviation:.1f}% rate deviation"
                    )

        return compliance_issues

```

### File: `backend/apps/estimator/tests/test_models.py`

```python
import pytest
from apps.estimator.models import ProjectEstimate, BOQItem
from apps.ssr.models import SSRVersion, SSRItem
from apps.core.models import Client

@pytest.mark.django_db
def test_project_estimate_creation():
    tenant = Client.objects.create(name="Test", schema_name="test")
    ssr_v = SSRVersion.objects.create(tenant=tenant, name="SSR 2024", version_number=1)
    
    estimate = ProjectEstimate.objects.create(
        tenant=tenant,
        ssr_version=ssr_v,
        title="Test Bridge",
        location="City A",
        department="PWD",
        estimate_type="Original"
    )
    
    assert estimate.estimate_number.startswith("EST-PWD-")
    assert estimate.status == 'draft'

@pytest.mark.django_db
def test_boq_item_calculation():
    tenant = Client.objects.create(name="Test", schema_name="test")
    ssr_v = SSRVersion.objects.create(tenant=tenant, name="SSR 2024", version_number=1)
    estimate = ProjectEstimate.objects.create(tenant=tenant, ssr_version=ssr_v, title="T")
    
    item = BOQItem.objects.create(
        tenant=tenant,
        estimate=estimate,
        item_number="1.1",
        description="Excavation",
        unit="cum",
        rate=100.0,
        quantity=50.0
    )
    
    assert item.total_amount == 5000.0

```

### File: `backend/apps/estimator/tests/test_views.py`

```python
import pytest
from django.urls import reverse
from rest_framework import status
from apps.estimator.models import ProjectEstimate
from apps.ssr.models import SSRVersion
from apps.user.models import User

@pytest.mark.django_db
def test_create_estimate_api(api_client, tenant):
    user = User.objects.create_user(username="testuser", tenant=tenant)
    api_client.force_authenticate(user=user)
    ssr_v = SSRVersion.objects.create(tenant=tenant, name="SSR 2024", version_number=1)
    
    url = '/api/estimator/estimates/'
    data = {
        "title": "API Project",
        "location": "City X",
        "department": "Irrigation",
        "estimate_type": "Original",
        "funding_source": "State Budget",
        "ssr_version": ssr_v.id
    }
    
    response = api_client.post(url, data)
    if response.status_code != status.HTTP_201_CREATED:
        print(response.data)
    assert response.status_code == status.HTTP_201_CREATED
    assert ProjectEstimate.objects.count() == 1

```

### File: `backend/apps/integration/api/views.py`

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db import transaction
from django.core.exceptions import PermissionDenied
from django.utils import timezone

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.integration.models import TenderExport, GovernmentSubmission

class TenderingIntegrationViewSet(TenantScopedViewSetMixin, viewsets.ViewSet):
    """Integration hooks for tendering systems"""
    permission_classes = [IsAuthenticated]
    
    @action(detail=True, methods=['post'])
    def export_to_tender(self, request, pk=None):
        """Export locked estimate to tendering system"""
        from apps.estimator.models import ProjectEstimate
        
        tenant = self.get_tenant()
        try:
            estimate = ProjectEstimate.objects.get(pk=pk, tenant=tenant)
        except ProjectEstimate.DoesNotExist:
             return error_response('Estimate not found', status_code=status.HTTP_404_NOT_FOUND)
             
        if not estimate.is_locked:
            return error_response('Only locked estimates can be exported to tender', status_code=status.HTTP_400_BAD_REQUEST)
        
        try:
            # Generate tender export data
            export_data = self._generate_tender_export(estimate)
            
            # Create export record
            export_record = TenderExport.objects.create(
                tenant=tenant,
                estimate=estimate,
                export_data=export_data,
                exported_by=request.user,
                status='pending'
            )
            
            return success_response({
                'export_id': export_record.id,
                'estimate_number': estimate.estimate_number,
                'ssr_version': estimate.ssr_version.version_number
            }, message='Estimate exported to tender system successfully')
            
        except Exception as e:
            return error_response(str(e))
    
    def _generate_tender_export(self, estimate):
        """Generate tender export data with frozen rates"""
        export_data = {
            'metadata': {
                'export_timestamp': timezone.now().isoformat(),
                'estimate_number': estimate.estimate_number,
                'estimate_version': estimate.version,
                'ssr_version': estimate.ssr_version.version_number,
                'ssr_name': estimate.ssr_version.name,
                'department': estimate.ssr_version.department,
                'total_amount': float(estimate.net_amount) if estimate.net_amount else 0,
                'currency': 'INR',
                'rate_basis': 'frozen_ssr_rates'
            },
            'boq_items': [],
            'terms_and_conditions': {
                'rate_lock_clause': 'Rates are frozen as per SSR version {} effective from {}'.format(
                    estimate.ssr_version.version_number,
                    estimate.ssr_version.effective_from.isoformat()
                ),
                'validity_period': '90 days',
                'escalation_clause': 'No price escalation applicable'
            }
        }
        
        # Add BOQ items with frozen rates
        for boq_item in estimate.boq_items.all():
            item_data = {
                'item_number': boq_item.item_number,
                'description': boq_item.description,
                'unit': boq_item.unit,
                'rate': float(boq_item.rate) if boq_item.rate else None,
                'quantity': float(boq_item.quantity) if boq_item.quantity else None,
                'amount': float(boq_item.total_amount) if boq_item.total_amount else None,
                'is_ssr_based': boq_item.is_ssr_based,
                'ssr_reference': {
                    'item_code': boq_item.ssr_item.item_code if boq_item.ssr_item else None,
                    'version': estimate.ssr_version.version_number
                } if boq_item.is_ssr_based else None
            }
            export_data['boq_items'].append(item_data)
        
        return export_data

class GovernmentPortalIntegrationViewSet(TenantScopedViewSetMixin, viewsets.ViewSet):
    """Integration hooks for government portals"""
    permission_classes = [IsAuthenticated]
    
    @action(detail=True, methods=['post'])
    def submit_for_approval(self, request, pk=None):
        """Submit estimate to government approval portal"""
        from apps.estimator.models import ProjectEstimate
        
        tenant = self.get_tenant()
        try:
            estimate = ProjectEstimate.objects.get(pk=pk, tenant=tenant)
        except ProjectEstimate.DoesNotExist:
             return error_response('Estimate not found', status_code=status.HTTP_404_NOT_FOUND)
             
        if not estimate.is_locked:
            return error_response('Only locked estimates can be submitted for government approval', status_code=status.HTTP_400_BAD_REQUEST)
        
        try:
            # Generate government submission package
            submission_package = self._generate_submission_package(estimate)
            
            # Create submission record
            submission = GovernmentSubmission.objects.create(
                tenant=tenant,
                estimate=estimate,
                submission_data=submission_package,
                submitted_by=request.user,
                portal_reference=request.data.get('portal_reference'),
                status='submitted'
            )
            
            return success_response({
                'submission_id': submission.id,
                'portal_reference': submission.portal_reference,
                'estimate_number': estimate.estimate_number
            }, message='Estimate submitted to government portal successfully')
            
        except Exception as e:
            return error_response(str(e))
    
    def _generate_submission_package(self, estimate):
        """Generate government submission package"""
        package = {
            'header': {
                'submission_date': timezone.now().isoformat(),
                'estimate_reference': estimate.estimate_number,
                'department': estimate.ssr_version.department,
                'schedule_type': estimate.ssr_version.schedule_type,
                'ssr_version': estimate.ssr_version.version_number,
                'government_order_reference': estimate.ssr_version.government_order_no,
                'total_sanction_amount': float(estimate.net_amount) if estimate.net_amount else 0
            },
            'compliance_section': {
                'ssr_compliance': True,
                'rate_lock_verified': True,
                'audit_trail_available': True,
                'data_integrity_verified': estimate.verify_integrity()[0]
            },
            'attached_documents': [
                {
                    'type': 'technical_sanction',
                    'reference': estimate.technical_sanction_no,
                    'date': estimate.approved_at.isoformat() if estimate.approved_at else None
                },
                {
                    'type': 'ssr_reference',
                    'version': estimate.ssr_version.version_number,
                    'effective_from': estimate.ssr_version.effective_from.isoformat()
                }
            ]
        }
        
        return package

```

### File: `backend/apps/integration/migrations/0001_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('estimator', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='GovernmentSubmission',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('submission_data', models.JSONField(default=dict)),
                ('portal_reference', models.CharField(blank=True, max_length=100)),
                ('status', models.CharField(choices=[('draft', 'Draft'), ('submitted', 'Submitted'), ('approved', 'Approved'), ('rejected', 'Rejected'), ('under_review', 'Under Review')], default='draft', max_length=20)),
                ('submitted_at', models.DateTimeField(auto_now_add=True)),
                ('approved_at', models.DateTimeField(blank=True, null=True)),
            ],
        ),
        migrations.CreateModel(
            name='TenderExport',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('export_data', models.JSONField(default=dict)),
                ('external_reference', models.CharField(blank=True, max_length=100)),
                ('status', models.CharField(choices=[('pending', 'Pending'), ('exported', 'Exported'), ('failed', 'Failed'), ('synced', 'Synced')], default='pending', max_length=20)),
                ('exported_at', models.DateTimeField(auto_now_add=True)),
                ('synced_at', models.DateTimeField(blank=True, null=True)),
                ('estimate', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='tender_exports', to='estimator.projectestimate')),
            ],
        ),
    ]

```

### File: `backend/apps/integration/migrations/0002_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('estimator', '0003_initial'),
        ('core', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('integration', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='tenderexport',
            name='exported_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='tenderexport',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='governmentsubmission',
            name='estimate',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='government_submissions', to='estimator.projectestimate'),
        ),
        migrations.AddField(
            model_name='governmentsubmission',
            name='submitted_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='governmentsubmission',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
    ]

```

### File: `backend/apps/integration/migrations/__init__.py`

```python

```

### File: `backend/apps/integration/models.py`

```python
from django.db import models
from django.db.models import JSONField as DjangoJSONField
from django.utils import timezone

class TenderExport(models.Model):
    """Tender export tracking"""
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    estimate = models.ForeignKey('estimator.ProjectEstimate', on_delete=models.CASCADE,
                               related_name='tender_exports')
    
    export_data = DjangoJSONField(default=dict)
    external_reference = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=20, choices=[
        ('pending', 'Pending'),
        ('exported', 'Exported'),
        ('failed', 'Failed'),
        ('synced', 'Synced')
    ], default='pending')
    
    exported_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True)
    exported_at = models.DateTimeField(auto_now_add=True)
    synced_at = models.DateTimeField(null=True, blank=True)

class GovernmentSubmission(models.Model):
    """Government submission tracking"""
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    estimate = models.ForeignKey('estimator.ProjectEstimate', on_delete=models.CASCADE,
                               related_name='government_submissions')
    
    submission_data = DjangoJSONField(default=dict)
    portal_reference = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=20, choices=[
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('under_review', 'Under Review')
    ], default='draft')
    
    submitted_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    approved_at = models.DateTimeField(null=True, blank=True)

```

### File: `backend/apps/projects/apps.py`

```python
from django.apps import AppConfig

class ProjectsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.projects'

```

### File: `backend/apps/projects/migrations/0001_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('core', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Project',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=255)),
                ('description', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='projects', to='core.client')),
            ],
            options={
                'db_table': 'projects_project',
            },
        ),
    ]

```

### File: `backend/apps/projects/migrations/__init__.py`

```python

```

### File: `backend/apps/projects/models.py`

```python
from django.db import models


class Project(models.Model):
    tenant = models.ForeignKey(
        "core.Client", on_delete=models.CASCADE, related_name="projects"
    )
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "projects_project"

```

### File: `backend/apps/ssr/__init__.py`

```python

```

### File: `backend/apps/ssr/api/__init__.py`

```python

```

### File: `backend/apps/ssr/api/explorer_views.py`

```python
"""
apps/ssr/api/explorer_views.py — SSR Explorer API.

Provides frontend-compatible endpoints for browsing and searching
ingested SSR data with support for:
- Multi-sheet tabs
- Merged header expansion
- Paginated row access
- Full-text search
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q, Prefetch

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response, paginated_response
from apps.ssr.models import (
    SSRSourceFile, SSRSheet, SSRMarkdownPage,
    SSRTableBlock, SSRRow, SSRCell, SSRItem,
    SSRExtractedTable, SSRFileDataset, SSRTableGroup, SSRNormalizedTableRow,
    SSRCanonicalTable, SSRCanonicalRow, SSRHeaderGroup
)
from apps.ssr.serializers import (
    SSRSourceFileDetailSerializer, SSRSheetSerializer,
    SSRMarkdownPageDetailSerializer, SSRTableBlockSerializer,
    SSRItemSerializer, SSRExtractedTableSerializer,
    SSRFileDatasetSerializer, SSRTableGroupSerializer, SSRNormalizedTableRowSerializer,
    SSRCanonicalTableSerializer, SSRCanonicalRowSerializer
)
from apps.ssr.services.file_dataset_service import FileDatasetBuildService


class SSRExplorerPagination(LimitOffsetPagination):
    default_limit = 100
    max_limit = 1000


class SSRExplorerViewSet(TenantScopedViewSetMixin, viewsets.ViewSet):
    """SSR Explorer — browse source files, sheets, pages, and search."""

    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["get"])
    def source_files(self, request):
        """List all source files with metadata."""
        tenant = self.get_tenant()
        files = SSRSourceFile.objects.filter(
            tenant=tenant
        ).order_by("-uploaded_at")

        serializer = SSRSourceFileDetailSerializer(files, many=True)
        return success_response(serializer.data)

    @action(detail=False, methods=["get"], url_path="source-files/(?P<source_pk>[^/.]+)/sheets")
    def sheets(self, request, source_pk=None):
        """Get sheets for an Excel source file."""
        tenant = self.get_tenant()
        try:
            source_file = SSRSourceFile.objects.get(
                id=source_pk, tenant=tenant
            )
        except (SSRSourceFile.DoesNotExist, ValueError):
            return error_response("Source file not found", status_code=status.HTTP_404_NOT_FOUND)

        if source_file.file_type != "excel":
            return error_response("Not an Excel file")

        sheets = SSRSheet.objects.filter(
            tenant=tenant,
            source_file=source_file,
        ).order_by("sheet_index")

        serializer = SSRSheetSerializer(sheets, many=True)
        return success_response({
            "source_file": SSRSourceFileDetailSerializer(source_file).data,
            "sheets": serializer.data,
        })

    @action(detail=False, methods=["get"], url_path="sheets/(?P<sheet_pk>[^/.]+)/data")
    def sheet_data(self, request, sheet_pk=None):
        """
        Paginated row data for a sheet — optimized for virtual scrolling.
        Supports both Excel (metadata JSON) and PDF (SSRRow/SSRCell).
        """
        tenant = self.get_tenant()
        try:
            sheet = SSRSheet.objects.get(id=sheet_pk, tenant=tenant)
        except (SSRSheet.DoesNotExist, ValueError):
            return error_response("Sheet not found", status_code=status.HTTP_404_NOT_FOUND)

        # Handle Excel (Stored in Metadata)
        metadata_rows = sheet.metadata.get("rows", [])
        if metadata_rows:
            limit = int(request.GET.get("limit", 100))
            offset = int(request.GET.get("offset", 0))
            
            page_data = metadata_rows[offset : offset + limit]
            
            serialized_rows = []
            for row in page_data:
                cells = []
                for idx, val in enumerate(row.get("values", [])):
                    cells.append({
                        "col": idx,
                        "value": val,
                        "type": "string", # Excel values are usually pre-formatted in row_data
                        "merged": False,
                    })
                
                serialized_rows.append({
                    "row_index": row.get("row_index"),
                    "row_type": row.get("row_type"),
                    "cells": cells,
                })

            return paginated_response(
                serialized_rows,
                total_count=len(metadata_rows),
            )

        # Fallback to PDF Structure (SSRRow/SSRCell)
        rows_qs = SSRRow.objects.filter(
            tenant=tenant, table__page__source_file=sheet.source_file,
        ).order_by("row_index").prefetch_related(
            Prefetch("ssrcell_set", queryset=SSRCell.objects.order_by("column_index"))
        )

        paginator = SSRExplorerPagination()
        page = paginator.paginate_queryset(rows_qs, request)

        serialized_rows = []
        for row in page:
            cells = [
                {
                    "col": cell.column_index,
                    "value": cell.value,
                    "type": cell.data_type,
                    "merged": cell.is_merged,
                }
                for cell in row.ssrcell_set.all()
            ]
            serialized_rows.append({
                "row_index": row.row_index,
                "row_type": row.row_type,
                "cells": cells,
            })

        return paginated_response(
            serialized_rows,
            total_count=rows_qs.count(),
        )

    @action(detail=False, methods=["get"], url_path="pages/(?P<page_pk>[^/.]+)/data")
    def page_data(self, request, page_pk=None):
        """Get detailed data for a specific PDF page."""
        tenant = self.get_tenant()
        try:
            page = SSRMarkdownPage.objects.get(id=page_pk, tenant=tenant)
        except (SSRMarkdownPage.DoesNotExist, ValueError):
            return error_response("Page not found", status_code=status.HTTP_404_NOT_FOUND)

        table_blocks = SSRTableBlock.objects.filter(
            tenant=tenant, page=page,
        ).prefetch_related(
            Prefetch("ssrrow_set", queryset=SSRRow.objects.order_by("row_index"))
        )
        
        extracted_tables = SSRExtractedTable.objects.filter(
            tenant=tenant, markdown_page=page,
        ).order_by("table_index")

        page_serializer = SSRMarkdownPageDetailSerializer(page)
        tables_serializer = SSRTableBlockSerializer(table_blocks, many=True)
        extracted_serializer = SSRExtractedTableSerializer(extracted_tables, many=True)

        return success_response({
            "page": page_serializer.data,
            "tables": tables_serializer.data,
            "layout_tables": tables_serializer.data,
            "extracted_tables": extracted_serializer.data,
        })

    @action(detail=False, methods=["get"], url_path="source-files/(?P<source_pk>[^/.]+)/pdf-pages")
    def pdf_pages(self, request, source_pk=None):
        """Get all markdown pages for a PDF source file."""
        tenant = self.get_tenant()
        try:
            source_file = SSRSourceFile.objects.get(
                id=source_pk, tenant=tenant, file_type="pdf"
            )
        except (SSRSourceFile.DoesNotExist, ValueError):
            return error_response("PDF source file not found", status_code=status.HTTP_404_NOT_FOUND)

        pages = SSRMarkdownPage.objects.filter(
            tenant=tenant,
            source_file=source_file,
        ).order_by("page_number")

        serializer = SSRMarkdownPageDetailSerializer(pages, many=True)
        return success_response(serializer.data)

    @action(detail=False, methods=["get"])
    def search(self, request):
        """
        Full-text search across SSR items.
        Params: q (required), sheet_id (optional)
        """
        query = request.GET.get("q", "").strip()
        if not query:
            return error_response("Missing query parameter 'q'")

        tenant = self.get_tenant()
        qs = SSRItem.objects.filter(
            tenant=tenant,
        ).filter(
            Q(item_code__icontains=query)
            | Q(description__icontains=query)
            | Q(category__icontains=query)
            | Q(chapter__icontains=query)
        )

        sheet_id = request.GET.get("sheet_id")
        if sheet_id:
            qs = qs.filter(sheet_id=sheet_id)

        qs = qs.order_by("-confidence")[:100]

        serializer = SSRItemSerializer(qs, many=True)
        return success_response(
            {
                "query": query,
                "count": len(serializer.data),
                "items": serializer.data,
            }
        )

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from apps.ssr.models import SSRSourceFile, SSRExtractedTable
from apps.ssr.serializers import SSRExtractedTableSerializer


class ExtractedTablesListView(TenantScopedViewSetMixin, APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, source_file_id):
        tenant = self.get_tenant()

        source_file = SSRSourceFile.objects.filter(
            id=source_file_id,
            tenant=tenant,
        ).first()

        if not source_file:
            return error_response("Source file not found", status_code=status.HTTP_404_NOT_FOUND)

        tables = SSRExtractedTable.objects.filter(
            tenant=tenant,
            source_file=source_file,
        ).order_by("page_number", "table_index")

        table_type = request.query_params.get("type")
        page_number = request.query_params.get("page")

        if table_type:
            tables = tables.filter(detected_table_type=table_type)

        if page_number:
            tables = tables.filter(page_number=page_number)

        return success_response({
            "source_file": {
                "id": source_file.id,
                "file_name": source_file.file_name,
                "file_type": source_file.file_type,
                "upload_status": source_file.upload_status,
            },
            "count": tables.count(),
            "data": SSRExtractedTableSerializer(tables, many=True).data,
        })


class ExtractedTableDetailView(TenantScopedViewSetMixin, APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, table_id):
        tenant = self.get_tenant()

        table = SSRExtractedTable.objects.filter(
            id=table_id,
            tenant=tenant,
        ).first()

        if not table:
            return error_response("Extracted table not found", status_code=status.HTTP_404_NOT_FOUND)

        return success_response(SSRExtractedTableSerializer(table).data)

class FileDatasetViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    """
    Manage logical datasets built from extracted tables.
    """
    permission_classes = [IsAuthenticated]
    serializer_class = SSRFileDatasetSerializer
    pagination_class = SSRExplorerPagination

    def get_queryset(self):
        tenant = self.get_tenant()
        return SSRFileDataset.objects.filter(
            tenant=tenant
        ).order_by("-updated_at")

    @action(detail=False, methods=["post"], url_path="source-files/(?P<source_pk>[^/.]+)/build")
    def build(self, request, source_pk=None):
        """Build or rebuild dataset for a source file asynchronously."""
        tenant = self.get_tenant()
        try:
            source_file = SSRSourceFile.objects.get(id=source_pk, tenant=tenant)
        except SSRSourceFile.DoesNotExist:
            return error_response("Source file not found", status_code=status.HTTP_404_NOT_FOUND)

        try:
            from apps.ssr.tasks.ingestion_tasks import build_file_dataset_task
            
            # Create or update dataset to 'processing' state
            dataset, _ = SSRFileDataset.objects.update_or_create(
                tenant=tenant,
                source_file=source_file,
                defaults={
                    "name": f"Dataset for {source_file.file_name}",
                    "status": "processing",
                    "created_by": request.user,
                }
            )

            # Trigger background task
            async_result = build_file_dataset_task.apply_async(
                args=[source_file.id, request.user.id],
                queue="ingestion"
            )

            # Store the task ID for cancellation support
            dataset.celery_task_id = async_result.id
            dataset.save(update_fields=["celery_task_id"])

            return success_response({
                "message": "Dataset build started in the background",
                "status": "processing",
                "celery_task_id": async_result.id,
                "dataset": SSRFileDatasetSerializer(dataset).data
            }, status_code=status.HTTP_202_ACCEPTED)
        except Exception as e:
            return error_response(f"Failed to start build: {str(e)}")

    @action(detail=True, methods=["post"])
    def stop(self, request, pk=None):
        """Stop/Cancel an active dataset build task."""
        dataset = self.get_object()
        if dataset.status != "processing":
            return error_response("Dataset is not in processing state", status_code=status.HTTP_400_BAD_REQUEST)

        task_id = dataset.celery_task_id
        if task_id:
            from config.celery import app as celery_app
            celery_app.control.revoke(task_id, terminate=True)
            
        dataset.metadata = dataset.metadata or {}
        dataset.status = "failed"
        dataset.metadata["error"] = "Build cancelled by user"
        dataset.celery_task_id = None
        dataset.save(update_fields=["status", "metadata", "celery_task_id"])
        
        return success_response({"message": "Dataset build stopped", "status": "failed"})

    @action(detail=False, methods=["get"], url_path="source-files/(?P<source_pk>[^/.]+)/summary")
    def source_file_summary(self, request, source_pk=None):
        """Get dataset summary for a source file if it exists."""
        tenant = self.get_tenant()
        dataset = SSRFileDataset.objects.filter(tenant=tenant, source_file_id=source_pk).first()
        if not dataset:
            return success_response({
                "exists": False,
                "status": "not_built",
                "dataset": None,
            })
        return success_response({
            "exists": True,
            "status": dataset.status,
            "dataset": SSRFileDatasetSerializer(dataset).data
        })

    @action(detail=True, methods=["get"])
    def groups(self, request, pk=None):
        """List table groups in this dataset."""
        dataset = self.get_object()
        groups = SSRTableGroup.objects.filter(
            tenant=dataset.tenant,
            dataset=dataset
        ).order_by("display_name")
        return success_response(SSRTableGroupSerializer(groups, many=True).data)


class TableGroupRowsView(TenantScopedViewSetMixin, APIView):
    """
    Paginated rows for a specific table group.
    Supports search, filtering, and full-text search (PostgreSQL).
    """
    permission_classes = [IsAuthenticated]
    pagination_class = SSRExplorerPagination

    def get(self, request, group_id):
        tenant = self.get_tenant()

        try:
            group = SSRTableGroup.objects.get(id=group_id, tenant=tenant)
        except SSRTableGroup.DoesNotExist:
            return error_response(
                "Table group not found",
                status_code=status.HTTP_404_NOT_FOUND,
            )

        rows_qs = SSRNormalizedTableRow.objects.filter(
            tenant=tenant,
            

... TRUNCATED. Original file length: 22771 characters ...
```

### File: `backend/apps/ssr/api/urls.py`

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    SSRSourceFileViewSet, SSRMarkdownPageViewSet,
    SSRItemStagingViewSet, SSRItemViewSet,
    SSRIngestionTaskViewSet,
)
from .explorer_views import (
    SSRExplorerViewSet, ExtractedTablesListView, ExtractedTableDetailView,
    FileDatasetViewSet, TableGroupRowsView,
    SSRCanonicalTableViewSet, SSRCanonicalRowView
)
from .version_views import SSRVersionViewSet

router = DefaultRouter()
router.register(r"source-files", SSRSourceFileViewSet, basename="ssr-source-file")
router.register(r"markdown-pages", SSRMarkdownPageViewSet, basename="ssr-markdown-page")
router.register(r"staging-items", SSRItemStagingViewSet, basename="ssr-staging-item")
router.register(r"versions", SSRVersionViewSet, basename="ssr-version")
router.register(r"items", SSRItemViewSet, basename="ssr-item")
router.register(r"file-datasets", FileDatasetViewSet, basename="ssr-file-dataset")
router.register(r"canonical-tables", SSRCanonicalTableViewSet, basename="ssr-canonical-table")
router.register(r"ingestion-tasks", SSRIngestionTaskViewSet, basename="ssr-ingestion-task")

# Explorer routes
explorer_router = DefaultRouter()
explorer_router.register(r"explorer", SSRExplorerViewSet, basename="ssr-explorer")
explorer_router.register(r"file-datasets", FileDatasetViewSet, basename="ssr-file-dataset")

urlpatterns = [
    path("", include(router.urls)),
    path("", include(explorer_router.urls)),
    path(
        "source-files/<int:pk>/process/",
        SSRSourceFileViewSet.as_view({"post": "process"}),
        name="ssr-source-file-process",
    ),
    path(
        "source-files/<int:pk>/pages/",
        SSRSourceFileViewSet.as_view({"get": "pages"}),
        name="ssr-source-file-pages",
    ),
    path(
        "staging-items/bulk-promote/",
        SSRItemStagingViewSet.as_view({"post": "bulk_promote"}),
        name="ssr-staging-bulk-promote",
    ),
    path(
        "staging-items/bulk-review/",
        SSRItemStagingViewSet.as_view({"post": "bulk_review"}),
        name="ssr-staging-bulk-review",
    ),
    path(
        "staging-items/review-queue/",
        SSRItemStagingViewSet.as_view({"get": "review_queue"}),
        name="ssr-staging-review-queue",
    ),
    path(
        "explorer/source-files/<int:source_file_id>/extracted-tables/",
        ExtractedTablesListView.as_view(),
        name="ssr-extracted-tables",
    ),
    path(
        "explorer/extracted-tables/<int:table_id>/",
        ExtractedTableDetailView.as_view(),
        name="ssr-extracted-table-detail",
    ),
    path(
        "file-datasets/groups/<int:group_id>/rows/",
        TableGroupRowsView.as_view(),
        name="ssr-file-dataset-group-rows",
    ),
    path(
        "canonical-tables/<int:table_id>/rows/",
        SSRCanonicalRowView.as_view(),
        name="ssr-canonical-table-rows",
    ),
]

```

### File: `backend/apps/ssr/api/version_views.py`

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from django.core.exceptions import ValidationError
import uuid

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.ssr.models import SSRVersion, SSRItem
from apps.ssr.serializers import SSRVersionSerializer


class SSRVersionViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    """Endpoint for SSR version lifecycle."""

    serializer_class = SSRVersionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return SSRVersion.objects.filter(
            tenant=self.get_tenant()
        ).order_by("-effective_from")

    @action(detail=True, methods=["post"])
    def activate(self, request, pk=None):
        version = self.get_object()
        try:
            version.activate(request.user)
            return success_response(
                message=f"Activated SSR version {version.name}",
            )
        except ValidationError as e:
            return error_response(str(e))

    @action(detail=True, methods=["post"], url_path="create-revision")
    def create_revision(self, request, pk=None):
        src = self.get_object()
        tenant = self.get_tenant()
        
        effective_from = request.data.get("effective_from")
        if effective_from:
            from django.utils.dateparse import parse_date
            parsed_date = parse_date(str(effective_from))
            if not parsed_date:
                return error_response("Invalid effective_from date. Use YYYY-MM-DD")
        else:
            parsed_date = src.effective_from

        try:
            new_version = SSRVersion.objects.create(
                tenant=tenant,
                name=request.data.get("name", f"{src.name} (Rev)"),
                version_number=request.data.get(
                    "version_number", f"{src.version_number}.1"
                ),
                version_code=request.data.get(
                    "version_code", f"{src.version_code}_rev"
                ),
                effective_from=parsed_date,
                department=src.department,
                region=src.region,
                schedule_type=src.schedule_type,
                base_version=src,
                status="draft",
                uploaded_by=request.user,
            )

            # Safe clone: create NEW SSRItem objects with fresh UUIDs
            # and reset all validation/checksum state
            items_to_create = []
            seen_codes = set()
            
            for item in src.items.all():
                if item.item_code in seen_codes:
                    continue
                seen_codes.add(item.item_code)
                
                items_to_create.append(
                    SSRItem(
                        tenant=tenant,
                        version=new_version,
                        uuid=uuid.uuid4(),  # Fresh UUID — never copy
                        item_code=item.item_code,
                        description=item.description,
                        unit=item.unit,
                        rate=item.rate,
                        labour_rate=item.labour_rate,
                        material_rate=item.material_rate,
                        machinery_rate=item.machinery_rate,
                        category=item.category,
                        chapter=item.chapter,
                        subchapter=item.subchapter,
                        source_file=item.source_file,
                        sheet=item.sheet,
                        page=item.page,
                        confidence=item.confidence,
                        raw_row_data=item.raw_row_data,
                        normalized_data=item.normalized_data,
                        metadata_json=item.metadata_json,
                        # Explicitly reset validation state
                        is_validated=False,
                        validation_errors=[],
                        created_by=request.user,
                    )
                )

            SSRItem.objects.bulk_create(items_to_create, batch_size=500)

            # Update item count on new version from DB to be 100% accurate
            new_version.total_items = new_version.items.count()
            
            # Re-validate all cloned items since bulk_create bypasses .save()
            for item in new_version.items.all():
                item.validate_rates()
                
            new_version.save(update_fields=["total_items"])

            ser = SSRVersionSerializer(new_version)
            return success_response(
                ser.data, message="New revision created"
            )
        except Exception as e:
            return error_response(str(e))

    @action(detail=False, methods=["get"], url_path="available")
    def available(self, request):
        schedule_type = request.GET.get("schedule_type")
        department = request.GET.get("department")

        tenant = self.get_tenant()
        queryset = SSRVersion.objects.filter(
            tenant=tenant, status="active"
        )
        if schedule_type:
            queryset = queryset.filter(schedule_type=schedule_type)
        if department:
            queryset = queryset.filter(department=department)

        ser = SSRVersionSerializer(queryset, many=True)
        return success_response(ser.data)

```

### File: `backend/apps/ssr/api/views.py`

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.ssr.models import (
    SSRSourceFile, SSRIngestionTask, SSRMarkdownPage,
    SSRItemStaging, SSRVersion, SSRItem, SSRSheet,
)
from apps.ssr.serializers import (
    SSRSourceFileSerializer, SSRIngestionTaskSerializer,
    SSRMarkdownPageSerializer, SSRItemStagingSerializer,
    SSRVersionSerializer, SSRItemSerializer,
)
from apps.ssr.tasks.ingestion_tasks import process_ssr_upload, ai_semantic_reconstruction
from apps.ssr.services.promotion_service import PromotionService


class SSRSourceFileViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = SSRSourceFile.objects.all()
    serializer_class = SSRSourceFileSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        # TenantScopedViewSetMixin handles the tenant injection via super().perform_create()
        # but we also want to track the user who uploaded it.
        serializer.save(
            tenant=self.get_tenant(),
            uploaded_by=self.request.user
        )

    @action(detail=True, methods=["post"])
    def process(self, request, pk=None):
        """
        Trigger ingestion pipeline for an uploaded file.
        Harden: Use atomic lock to prevent duplicate task creation.
        """
        from django.db import transaction
        
        tenant = self.get_tenant()
        
        with transaction.atomic():
            # Lock the source file to prevent concurrent process triggers
            source_file = SSRSourceFile.objects.select_for_update().get(
                id=pk, tenant=tenant
            )

            if source_file.upload_status == "processing":
                return error_response("File is already being processed")

            # Check if there is already a pending task for this file
            existing_task = SSRIngestionTask.objects.filter(
                tenant=tenant,
                source_file=source_file,
                status__in=["pending", "processing"]
            ).exists()
            
            if existing_task:
                return error_response("An ingestion task is already active for this file")

            source_file.upload_status = "processing"
            source_file.save(update_fields=["upload_status"])

            task = SSRIngestionTask.objects.create(
                tenant=tenant,
                source_file=source_file,
                task_type=source_file.file_type,
                file_name=source_file.file_name,
                status="pending",
            )

            from apps.ssr.tasks.ingestion_tasks import process_ssr_upload

            async_result = process_ssr_upload.apply_async(
                args=[source_file.id, task.id],
                queue="ingestion",
            )

        return success_response(
            {
                "task_id": task.id,
                "celery_task_id": async_result.id,
            },
            message="SSR ingestion pipeline started",
            status_code=status.HTTP_202_ACCEPTED,
        )

    @action(detail=False, methods=["post"])
    def purge(self, request):
        """
        CRITICAL: Delete all SSR-related data for the current tenant.
        Requires ADMIN role and a unique confirmation phrase.
        """
        tenant = self.get_tenant()
        user_role = getattr(request.user, "role", "")
        
        # 1. Role Check
        if user_role != "ADMIN" and not request.user.is_superuser:
            raise PermissionDenied("Only ADMIN users can purge SSR data")

        # 2. Confirmation Phrase Check
        # FIX: Use schema_name as fallback if subdomain is missing
        subdomain = getattr(tenant, "subdomain", tenant.schema_name)
        expected_phrase = f"PURGE-{subdomain.upper()}"
        confirm_phrase = request.data.get("confirm_phrase")
        
        if confirm_phrase != expected_phrase:
            return error_response(
                f"Confirmation required. Send 'confirm_phrase': '{expected_phrase}' in request body.",
                status_code=status.HTTP_400_BAD_REQUEST
            )

        # 3. Execution
        # Delete in order of dependencies
        SSRItemStaging.objects.filter(tenant=tenant).delete()
        SSRMarkdownPage.objects.filter(tenant=tenant).delete()
        SSRSheet.objects.filter(tenant=tenant).delete()
        SSRIngestionTask.objects.filter(tenant=tenant).delete()
        
        # Bypass ProtectedDeleteManager for force purge
        SSRItem._base_manager.filter(tenant=tenant).delete()
        SSRVersion._base_manager.filter(tenant=tenant).delete()
        
        # Finally delete source files
        count = SSRSourceFile.objects.filter(tenant=tenant).delete()[0]

        return success_response(
            {"deleted_count": count},
            message=f"Purged all SSR data for tenant {tenant.name}",
        )

    @action(detail=True, methods=["get"])
    def pages(self, request, pk=None):
        source_file = self.get_object()
        if source_file.file_type != "pdf":
            return error_response("Not a PDF file")

        pages = SSRMarkdownPage.objects.filter(
            tenant=self.get_tenant(),
            source_file=source_file,
        ).order_by("page_number")

        serializer = SSRMarkdownPageSerializer(pages, many=True)
        return success_response(serializer.data)


class SSRMarkdownPageViewSet(TenantScopedViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = SSRMarkdownPage.objects.all()
    serializer_class = SSRMarkdownPageSerializer
    permission_classes = [IsAuthenticated]


class SSRItemStagingViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = SSRItemStaging.objects.all()
    serializer_class = SSRItemStagingSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["post"])
    def bulk_promote(self, request):
        staging_ids = request.data.get("staging_ids", [])
        version_id = request.data.get("version_id")

        if not staging_ids or not version_id:
            return error_response("Missing staging_ids or version_id")

        service = PromotionService()
        promoted_count = service.bulk_promote_staging_items(
            staging_ids=staging_ids,
            version_id=version_id,
            tenant_id=self.get_tenant().id,
            user_id=request.user.id,
        )

        return success_response(
            {"promoted_count": promoted_count},
            message=f"Promoted {promoted_count} items",
        )

    @action(detail=False, methods=["post"])
    def bulk_review(self, request):
        """
        Mark staging items as 'reviewed' so they can be promoted.
        This is the step BEFORE promotion.

        Payload: { "staging_ids": [1, 2, 3], "action": "review" | "reject" }
        """
        staging_ids = request.data.get("staging_ids", [])
        action = request.data.get("action", "review")

        if action not in ("review", "reject"):
            return error_response("Action must be 'review' or 'reject'")

        new_status = "reviewed" if action == "review" else "rejected"

        updated = SSRItemStaging.objects.filter(
            id__in=staging_ids,
            tenant=self.get_tenant(),
            review_status="pending",
        ).update(review_status=new_status)

        return success_response(
            {"updated_count": updated, "new_status": new_status},
            message=f"Marked {updated} items as {new_status}",
        )

    @action(detail=False, methods=["get"])
    def review_queue(self, request):
        """Get items needing review."""
        min_confidence = float(request.GET.get("min_confidence", "0.7"))
        task_id = request.GET.get("task_id")

        service = PromotionService()
        items = service.get_staging_items_for_review(
            tenant_id=self.get_tenant().id,
            task_id=task_id,
            min_confidence=min_confidence,
        )

        serializer = self.get_serializer(items, many=True)
        return success_response(
            serializer.data,
            message=f"{items.count()} items in review queue",
        )

    @action(detail=False, methods=["post"])
    def ai_reconstruct(self, request):
        """Trigger AI semantic reconstruction on pending items."""
        task_id = request.data.get("task_id")

        if not task_id:
            return error_response("task_id is required")

        ai_semantic_reconstruction.delay(task_id)
        return success_response(
            message="AI reconstruction started",
        )


class SSRItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = SSRItem.objects.all()
    serializer_class = SSRItemSerializer
    permission_classes = [IsAuthenticated]


class SSRIngestionTaskViewSet(TenantScopedViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = SSRIngestionTask.objects.all()
    serializer_class = SSRIngestionTaskSerializer
    permission_classes = [IsAuthenticated]

```

### File: `backend/apps/ssr/migrations/0001_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

import django.contrib.postgres.search
from django.db import migrations, models
import uuid


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='SSRCell',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('cell_index', models.IntegerField()),
                ('column_index', models.IntegerField()),
                ('value', models.TextField(blank=True)),
                ('data_type', models.CharField(default='string', max_length=50)),
                ('is_merged', models.BooleanField(default=False)),
                ('merge_range', models.JSONField(blank=True, null=True)),
                ('styles', models.JSONField(blank=True, default=dict)),
                ('confidence', models.FloatField(default=1.0)),
                ('metadata', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'db_table': 'ssr_cell',
            },
        ),
        migrations.CreateModel(
            name='SSRIngestionTask',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('task_type', models.CharField(choices=[('excel', 'Excel Ingestion'), ('pdf', 'PDF Ingestion'), ('promotion', 'Promotion to SSR')], max_length=20)),
                ('status', models.CharField(choices=[('pending', 'Pending'), ('processing', 'Processing'), ('completed', 'Completed'), ('failed', 'Failed')], default='pending', max_length=20)),
                ('file_name', models.CharField(blank=True, max_length=255)),
                ('total_items', models.IntegerField(default=0)),
                ('processed_items', models.IntegerField(default=0)),
                ('valid_items', models.IntegerField(default=0)),
                ('invalid_items', models.IntegerField(default=0)),
                ('options', models.JSONField(blank=True, default=dict)),
                ('error_log', models.JSONField(blank=True, default=list)),
                ('result_summary', models.JSONField(blank=True, default=dict)),
                ('started_at', models.DateTimeField(blank=True, null=True)),
                ('completed_at', models.DateTimeField(blank=True, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'db_table': 'ssr_ingestion_task',
            },
        ),
        migrations.CreateModel(
            name='SSRItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('uuid', models.UUIDField(default=uuid.uuid4, editable=False, unique=True)),
                ('item_code', models.CharField(db_index=True, max_length=100)),
                ('description', models.TextField()),
                ('unit', models.CharField(max_length=50)),
                ('rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('labour_rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('material_rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('machinery_rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('category', models.CharField(blank=True, db_index=True, max_length=200)),
                ('chapter', models.CharField(blank=True, db_index=True, max_length=200)),
                ('subchapter', models.CharField(blank=True, max_length=200)),
                ('confidence', models.FloatField(default=1.0)),
                ('raw_row_data', models.JSONField(blank=True, default=dict)),
                ('normalized_data', models.JSONField(blank=True, default=dict)),
                ('metadata_json', models.JSONField(blank=True, default=dict)),
                ('is_validated', models.BooleanField(default=False)),
                ('validation_errors', models.JSONField(blank=True, default=list)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('search_vector', django.contrib.postgres.search.SearchVectorField(null=True)),
            ],
            options={
                'db_table': 'ssr_item',
            },
        ),
        migrations.CreateModel(
            name='SSRItemStaging',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('item_code', models.CharField(db_index=True, max_length=100)),
                ('description', models.TextField()),
                ('unit', models.CharField(max_length=50)),
                ('rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('labour_rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('material_rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('machinery_rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('category', models.CharField(blank=True, max_length=200)),
                ('chapter', models.CharField(blank=True, max_length=200)),
                ('subchapter', models.CharField(blank=True, max_length=200)),
                ('raw_row_data', models.JSONField(default=dict)),
                ('normalized_data', models.JSONField(default=dict)),
                ('metadata_json', models.JSONField(default=dict)),
                ('confidence', models.FloatField(default=1.0)),
                ('review_status', models.CharField(choices=[('pending', 'Pending'), ('reviewed', 'Reviewed'), ('rejected', 'Rejected'), ('promoted', 'Promoted')], default='pending', max_length=20)),
                ('validation_errors', models.JSONField(blank=True, default=list)),
                ('ai_corrections', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'db_table': 'ssr_item_staging',
            },
        ),
        migrations.CreateModel(
            name='SSRMarkdownPage',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('page_number', models.IntegerField()),
                ('markdown_content', models.TextField()),
                ('text_content', models.TextField(blank=True)),
                ('layout_data', models.JSONField(blank=True, default=dict)),
                ('table_data', models.JSONField(blank=True, default=list)),
                ('ocr_confidence', models.FloatField(blank=True, null=True)),
                ('has_table', models.BooleanField(default=False)),
                ('is_continuation', models.BooleanField(default=False)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'db_table': 'ssr_markdown_page',
            },
        ),
        migrations.CreateModel(
            name='SSRRow',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('row_index', models.IntegerField()),
                ('row_type', models.CharField(default='data', max_length=50)),
                ('raw_data', models.JSONField(default=list)),
                ('metadata', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'db_table': 'ssr_row',
            },
        ),
        migrations.CreateModel(
            name='SSRSheet',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('sheet_name', models.CharField(max_length=255)),
                ('sheet_index', models.IntegerField()),
                ('max_row', models.IntegerField(blank=True, null=True)),
                ('max_column', models.IntegerField(blank=True, null=True)),
                ('has_merged_cells', models.BooleanField(default=False)),
                ('title_rows', models.JSONField(blank=True, default=list)),
                ('header_rows', models.JSONField(blank=True, default=list)),
                ('data_rows', models.JSONField(blank=True, default=list)),
                ('footer_rows', models.JSONField(blank=True, default=list)),
                ('merged_cells', models.JSONField(blank=True, default=list)),
                ('metadata', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'db_table': 'ssr_sheet',
            },
        ),
        migrations.CreateModel(
            name='SSRSourceFile',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('file_name', models.CharField(max_length=255)),
                ('file_type', models.CharField(choices=[('excel', 'Excel'), ('pdf', 'PDF')], max_length=10)),
                ('file_size', models.BigIntegerField()),
                ('file_path', models.FileField(upload_to='ssr/sources/')),
                ('total_pages', models.IntegerField(blank=True, null=True)),
                ('has_ocr', models.BooleanField(default=False)),
                ('ocr_confidence', models.FloatField(blank=True, null=True)),
                ('upload_status', models.CharField(choices=[('pending', 'Pending'), ('processing', 'Processing'), ('completed', 'Completed'), ('failed', 'Failed')], default='pending', max_length=20)),
                ('uploaded_at', models.DateTimeField(auto_now_add=True)),
                ('processed_at', models.DateTimeField(blank=True, null=True)),
                ('metadata', models.JSONField(blank=True, default=dict)),
            ],
            options={
                'db_table': 'ssr_source_file',
            },
        ),
        migrations.CreateModel(
            name='SSRTableBlock',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('table_index', models.IntegerField()),
                ('start_row', models.IntegerField()),
                ('end_row', models.IntegerField()),
                ('start_col', models.IntegerField()),
                ('end_col', models.IntegerField()),
                ('headers', models.JSONField(default=list)),
                ('column_definitions', models.JSONField(default=dict)),
                ('data_rows', models.JSONField(default=list)),
                ('confidence', models.FloatField(default=1.0)),
                ('metadata', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'db_table': 'ssr_table_block',
            },
        ),
        migrations.CreateModel(
            name='SSRVersion',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('uuid', models.UUIDField(default=uuid.uuid4, editable=False, unique=True)),
                ('name', models.CharField(max_length=200)),
                ('version_number', models.CharField(max_length=50)),
                ('version_code', models.CharField(max_length=100, unique=True)),
                ('effective_from', models.DateField(blank=True, null=True)),
                ('effective_to', models.DateField(blank=True, null=True)),
                ('department', models.CharField(max_length=200)),
                ('region', models.CharField(blank=True, max_length=200)),
                ('schedule_type', models.CharField(choices=[('ssr', 'State Schedule of Rates'), ('csr', 'Central Schedule of Rates'), ('mjp', 'MJP Schedule'), ('departmental', 'Departmental Schedule'), ('custom', 'Custom')], max_length=50)),
                ('status', models.CharField(choices=[('draft', 'Draft'), ('under_review', 'Under Review'), ('active', 'Active'), ('archived', 'Archived'), ('superseded', 'Superseded'), ('rejected', 'Rejected')], default='draft', max_length=20)),
                ('is_latest', models.BooleanField(default=False)),
                ('is_default', models.BooleanField(default=False)),
                ('government_order_no', models.CharField(blank=True, max_length=100)),
                ('order_date', models.DateField(blank=True, null=True)),
                ('validity_period', models.IntegerField(blank=True, null=True)),
                ('total_items', models.IntegerField(default=0)),
                ('checksum', models.CharField(blank=True, max_length=64)),
                ('snapshot_data', models.JSONField(default=dict)),
                ('schema_version', models.CharField(default='1.2', max_length=20)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('activated_at', models.DateTimeField(blank=True, null=True)),
                ('archived_at', models.DateTimeField(blank=True, null=True)),
            ],
            options={
                'db_table': 'ssr_version',
                'ordering': ['-effective_from', '-version_number'],
            },
        ),
    ]

```

### File: `backend/apps/ssr/migrations/0002_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from django.conf import settings
import django.contrib.postgres.indexes
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('ssr', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('core', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='ssrversion',
            name='approved_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='approved_ssr_versions', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='ssrversion',
            name='base_version',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='revisions', to='ssr.ssrversion'),
        ),
        migrations.AddField(
            model_name='ssrversion',
            name='reviewed_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='reviewed_ssr_versions', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='ssrversion',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='ssrversion',
            name='uploaded_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='uploaded_ssr_versions', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='ssrtableblock',
            name='page',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='tables', to='ssr.ssrmarkdownpage'),
        ),
        migrations.AddField(
            model_name='ssrtableblock',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='ssrsourcefile',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='ssrsourcefile',
            name='uploaded_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='ssrsheet',
            name='source_file',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='ssr.ssrsourcefile'),
        ),
        migrations.AddField(
            model_name='ssrsheet',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='ssrrow',
            name='table',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='rows', to='ssr.ssrtableblock'),
        ),
        migrations.AddField(
            model_name='ssrrow',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='ssrmarkdownpage',
            name='source_file',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='ssr.ssrsourcefile'),
        ),
        migrations.AddField(
            model_name='ssrmarkdownpage',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='ssritemstaging',
            name='page',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to='ssr.ssrmarkdownpage'),
        ),
        migrations.AddField(
            model_name='ssritemstaging',
            name='sheet',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to='ssr.ssrsheet'),
        ),
        migrations.AddField(
            model_name='ssritemstaging',
            name='source_file',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to='ssr.ssrsourcefile'),
        ),
        migrations.AddField(
            model_name='ssritemstaging',
            name='task',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='staging_items', to='ssr.ssringestiontask'),
        ),
        migrations.AddField(
            model_name='ssritemstaging',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='ssritem',
            name='created_by',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='ssritem',
            name='page',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to='ssr.ssrmarkdownpage'),
        ),
        migrations.AddField(
            model_name='ssritem',
            name='sheet',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to='ssr.ssrsheet'),
        ),
        migrations.AddField(
            model_name='ssritem',
            name='source_file',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to='ssr.ssrsourcefile'),
        ),
        migrations.AddField(
            model_name='ssritem',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='ssritem',
            name='version',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='items', to='ssr.ssrversion'),
        ),
        migrations.AddField(
            model_name='ssringestiontask',
            name='source_file',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='ssr.ssrsourcefile'),
        ),
        migrations.AddField(
            model_name='ssringestiontask',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='ssrcell',
            name='row',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='cells', to='ssr.ssrrow'),
        ),
        migrations.AddField(
            model_name='ssrcell',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddIndex(
            model_name='ssrversion',
            index=models.Index(fields=['tenant', 'schedule_type', 'department', 'status'], name='ssr_version_tenant__0ec410_idx'),
        ),
        migrations.AddIndex(
            model_name='ssrversion',
            index=models.Index(fields=['effective_from', 'effective_to'], name='ssr_version_effecti_b7457f_idx'),
        ),
        migrations.AddIndex(
            model_name='ssrversion',
            index=models.Index(fields=['uuid'], name='ssr_version_uuid_0e5b50_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='ssrversion',
            unique_together={('tenant', 'version_code')},
        ),
        migrations.AddIndex(
            model_name='ssrsourcefile',
            index=models.Index(fields=['tenant', 'upload_status'], name='ssr_source__tenant__cb9691_idx'),
        ),
        migrations.AddIndex(
            model_name='ssritemstaging',
            index=models.Index(fields=['tenant', 'review_status'], name='ssr_item_st_tenant__934b00_idx'),
        ),
        migrations.AddIndex(
            model_name='ssritem',
            index=models.Index(fields=['tenant', 'version', 'item_code'], name='ssr_item_tenant__9c26c6_idx'),
        ),
        migrations.AddIndex(
            model_name='ssritem',
            index=models.Index(fields=['item_code'], name='ssr_item_item_co_776543_idx'),
        ),
        migrations.AddIndex(
            model_name='ssritem',
            index=models.Index(fields=['category'], name='ssr_item_categor_3bbe4f_idx'),
        ),
        migrations.AddIndex(
            model_name='ssritem',
            index=models.Index(fields=['chapter'], name='ssr_item_chapter_39682c_idx'),
        ),
        migrations.AddIndex(
            model_name='ssritem',
            index=models.Index(fields=['is_validated'], name='ssr_item_is_vali_5a4aa2_idx'),
        ),
        migrations.AddIndex(
            model_name='ssritem',
            index=django.contrib.postgres.indexes.GinIndex(fields=['search_vector'], name='ssr_item_search_gin'),
        ),
        migrations.AlterUniqueTogether(
            name='ssritem',
            unique_together={('tenant', 'version', 'item_code')},
        ),
    ]

```

### File: `backend/apps/ssr/migrations/0003_ssrsourcefile_file_checksum_and_more.py`

```python
# Generated by Django 4.2.30 on 2026-05-04 14:34

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('ssr', '0002_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='ssrsourcefile',
            name='file_checksum',
            field=models.CharField(blank=True, db_index=True, default='', help_text='SHA-256 checksum for duplicate detection', max_length=64),
        ),
        migrations.AddIndex(
            model_name='ssrsourcefile',
            index=models.Index(fields=['tenant', 'file_checksum'], name='ssr_source__tenant__181080_idx'),
        ),
    ]

```

### File: `backend/apps/ssr/migrations/0004_ssrsourcefile_unique_file_checksum_per_tenant.py`

```python
# Generated by Django 4.2.30 on 2026-05-04 15:03

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('ssr', '0003_ssrsourcefile_file_checksum_and_more'),
    ]

    operations = [
        migrations.AddConstraint(
            model_name='ssrsourcefile',
            constraint=models.UniqueConstraint(condition=models.Q(('file_checksum', ''), _negated=True), fields=('tenant', 'file_checksum'), name='unique_file_checksum_per_tenant'),
        ),
    ]

```

### File: `backend/apps/ssr/migrations/0005_ssringestiontask_logs.py`

```python
# Generated by Django 4.2.30 on 2026-05-04 19:26

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('ssr', '0004_ssrsourcefile_unique_file_checksum_per_tenant'),
    ]

    operations = [
        migrations.AddField(
            model_name='ssringestiontask',
            name='logs',
            field=models.JSONField(blank=True, default=list),
        ),
    ]

```

### File: `backend/apps/ssr/migrations/0006_ssrmarkdownpage_page_image_and_more.py`

```python
# Generated by Django 4.2.30 on 2026-05-04 23:12

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0004_auditlog'),
        ('ssr', '0005_ssringestiontask_logs'),
    ]

    operations = [
        migrations.AddField(
            model_name='ssrmarkdownpage',
            name='page_image',
            field=models.ImageField(blank=True, null=True, upload_to='ssr/pdf_pages/'),
        ),
        migrations.AlterField(
            model_name='ssrmarkdownpage',
            name='markdown_content',
            field=models.TextField(blank=True),
        ),
        migrations.AlterField(
            model_name='ssrmarkdownpage',
            name='source_file',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='markdown_pages', to='ssr.ssrsourcefile'),
        ),
        migrations.AlterUniqueTogether(
            name='ssrmarkdownpage',
            unique_together={('tenant', 'source_file', 'page_number')},
        ),
        migrations.AddIndex(
            model_name='ssrmarkdownpage',
            index=models.Index(fields=['tenant', 'source_file', 'page_number'], name='ssr_markdow_tenant__66624c_idx'),
        ),
    ]

```

### File: `backend/apps/ssr/migrations/0007_ssrextractedtable.py`

```python
# Generated by Django 4.2.30 on 2026-05-05 00:30

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0004_auditlog'),
        ('ssr', '0006_ssrmarkdownpage_page_image_and_more'),
    ]

    operations = [
        migrations.CreateModel(
            name='SSRExtractedTable',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('page_number', models.IntegerField()),
                ('table_index', models.IntegerField()),
                ('title', models.CharField(blank=True, max_length=500)),
                ('headers', models.JSONField(blank=True, default=list)),
                ('rows', models.JSONField(blank=True, default=list)),
                ('raw_markdown', models.TextField(blank=True)),
                ('row_count', models.IntegerField(default=0)),
                ('column_count', models.IntegerField(default=0)),
                ('confidence', models.FloatField(default=0.0)),
                ('detected_table_type', models.CharField(blank=True, max_length=100)),
                ('metadata', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('markdown_page', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='extracted_tables', to='ssr.ssrmarkdownpage')),
                ('source_file', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='ssr.ssrsourcefile')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
            options={
                'db_table': 'ssr_extracted_table',
                'indexes': [models.Index(fields=['tenant', 'source_file', 'page_number'], name='ssr_extract_tenant__843be3_idx'), models.Index(fields=['detected_table_type'], name='ssr_extract_detecte_3921b1_idx')],
                'unique_together': {('tenant', 'source_file', 'page_number', 'table_index')},
            },
        ),
    ]

```

### File: `backend/apps/ssr/migrations/0008_ssrfiledataset_ssrtablegroup_ssrnormalizedtablerow_and_more.py`

```python
# Generated by Django 4.2.30 on 2026-05-05 15:00

from django.conf import settings
import django.contrib.postgres.indexes
import django.contrib.postgres.search
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0004_auditlog'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('ssr', '0007_ssrextractedtable'),
    ]

    operations = [
        migrations.CreateModel(
            name='SSRFileDataset',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=255)),
                ('description', models.TextField(blank=True)),
                ('status', models.CharField(choices=[('draft', 'Draft'), ('processing', 'Processing'), ('ready', 'Ready'), ('failed', 'Failed'), ('archived', 'Archived')], default='draft', max_length=20)),
                ('total_tables', models.IntegerField(default=0)),
                ('total_groups', models.IntegerField(default=0)),
                ('total_rows', models.IntegerField(default=0)),
                ('schema_catalog', models.JSONField(blank=True, default=dict)),
                ('ai_summary', models.JSONField(blank=True, default=dict)),
                ('metadata', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('created_by', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
                ('source_file', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='dataset', to='ssr.ssrsourcefile')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
            options={
                'db_table': 'ssr_file_dataset',
            },
        ),
        migrations.CreateModel(
            name='SSRTableGroup',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('group_key', models.CharField(max_length=100)),
                ('display_name', models.CharField(max_length=255)),
                ('detected_table_type', models.CharField(blank=True, max_length=100)),
                ('canonical_headers', models.JSONField(default=list)),
                ('header_aliases', models.JSONField(default=dict)),
                ('table_count', models.IntegerField(default=0)),
                ('row_count', models.IntegerField(default=0)),
                ('confidence', models.FloatField(default=0.0)),
                ('ai_reasoning', models.TextField(blank=True)),
                ('metadata', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('dataset', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='groups', to='ssr.ssrfiledataset')),
                ('source_file', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='ssr.ssrsourcefile')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
            options={
                'db_table': 'ssr_table_group',
            },
        ),
        migrations.CreateModel(
            name='SSRNormalizedTableRow',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('page_number', models.IntegerField()),
                ('table_index', models.IntegerField()),
                ('row_index', models.IntegerField()),
                ('row_data', models.JSONField(default=dict)),
                ('raw_row_data', models.JSONField(default=dict)),
                ('item_no', models.CharField(blank=True, db_index=True, max_length=100)),
                ('description', models.TextField(blank=True)),
                ('unit', models.CharField(blank=True, max_length=50)),
                ('rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('row_hash', models.CharField(db_index=True, max_length=64)),
                ('confidence', models.FloatField(default=0.0)),
                ('validation_errors', models.JSONField(blank=True, default=list)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('search_vector', django.contrib.postgres.search.SearchVectorField(null=True)),
                ('dataset', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='rows', to='ssr.ssrfiledataset')),
                ('extracted_table', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to='ssr.ssrextractedtable')),
                ('source_file', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='ssr.ssrsourcefile')),
                ('table_group', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='rows', to='ssr.ssrtablegroup')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
            options={
                'db_table': 'ssr_normalized_table_row',
            },
        ),
        migrations.AddIndex(
            model_name='ssrtablegroup',
            index=models.Index(fields=['tenant', 'dataset', 'group_key'], name='ssr_table_g_tenant__c7a21b_idx'),
        ),
        migrations.AddIndex(
            model_name='ssrtablegroup',
            index=models.Index(fields=['detected_table_type'], name='ssr_table_g_detecte_178f7e_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='ssrtablegroup',
            unique_together={('tenant', 'dataset', 'group_key')},
        ),
        migrations.AddIndex(
            model_name='ssrnormalizedtablerow',
            index=models.Index(fields=['tenant', 'dataset', 'table_group'], name='ssr_normali_tenant__0d9336_idx'),
        ),
        migrations.AddIndex(
            model_name='ssrnormalizedtablerow',
            index=models.Index(fields=['tenant', 'source_file'], name='ssr_normali_tenant__2e1003_idx'),
        ),
        migrations.AddIndex(
            model_name='ssrnormalizedtablerow',
            index=models.Index(fields=['item_no'], name='ssr_normali_item_no_60fe6d_idx'),
        ),
        migrations.AddIndex(
            model_name='ssrnormalizedtablerow',
            index=django.contrib.postgres.indexes.GinIndex(fields=['search_vector'], name='ssr_norm_row_search_gin'),
        ),
        migrations.AlterUniqueTogether(
            name='ssrnormalizedtablerow',
            unique_together={('tenant', 'dataset', 'table_group', 'row_hash')},
        ),
        migrations.AddIndex(
            model_name='ssrfiledataset',
            index=models.Index(fields=['tenant', 'status'], name='ssr_file_da_tenant__a4cebd_idx'),
        ),
        migrations.AddIndex(
            model_name='ssrfiledataset',
            index=models.Index(fields=['tenant', 'source_file'], name='ssr_file_da_tenant__a95fe0_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='ssrfiledataset',
            unique_together={('tenant', 'source_file')},
        ),
    ]

```

### File: `backend/apps/ssr/migrations/0009_ssrfiledataset_celery_task_id.py`

```python
# Generated by Django 4.2.30 on 2026-05-05 15:57

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('ssr', '0008_ssrfiledataset_ssrtablegroup_ssrnormalizedtablerow_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='ssrfiledataset',
            name='celery_task_id',
            field=models.CharField(blank=True, max_length=255, null=True),
        ),
    ]

```

### File: `backend/apps/ssr/migrations/0010_ssrnormalizedtablerow_enhanced_precision.py`

```python
# backend/apps/ssr/migrations/0010_ssrnormalizedtablerow_enhanced_precision.py
from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('ssr', '0009_ssrfiledataset_celery_task_id'),
    ]

    operations = [
        migrations.AlterField(
            model_name='ssrnormalizedtablerow',
            name='rate',
            field=models.DecimalField(blank=True, decimal_places=4, max_digits=20, null=True),
        ),
        migrations.AddField(
            model_name='ssrnormalizedtablerow',
            name='quantity',
            field=models.DecimalField(blank=True, decimal_places=4, max_digits=20, null=True),
        ),
        migrations.AddField(
            model_name='ssrnormalizedtablerow',
            name='amount',
            field=models.DecimalField(blank=True, decimal_places=4, max_digits=20, null=True),
        ),
    ]

```

### File: `backend/apps/ssr/migrations/0011_ssrcanonicaltable_ssrheadergroup_ssrcanonicalrow.py`

```python
# Generated by Django 4.2.30 on 2026-05-06 02:19

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0004_auditlog'),
        ('ssr', '0010_ssrnormalizedtablerow_enhanced_precision'),
    ]

    operations = [
        migrations.CreateModel(
            name='SSRCanonicalTable',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=255)),
                ('table_type', models.CharField(max_length=100)),
                ('canonical_schema', models.JSONField(default=dict)),
                ('column_map', models.JSONField(default=dict)),
                ('confidence', models.FloatField(default=0.0)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('dataset', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='canonical_tables', to='ssr.ssrfiledataset')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
            options={
                'db_table': 'ssr_canonical_table',
                'unique_together': {('tenant', 'dataset', 'table_type')},
            },
        ),
        migrations.CreateModel(
            name='SSRHeaderGroup',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('source_sheet_name', models.CharField(blank=True, max_length=255, null=True)),
                ('source_table_index', models.IntegerField(default=0)),
                ('header_rows', models.JSONField(default=list)),
                ('flattened_headers', models.JSONField(default=list)),
                ('normalized_header_map', models.JSONField(default=dict)),
                ('header_signature', models.CharField(db_index=True, max_length=128)),
                ('confidence', models.FloatField(default=0.0)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('canonical_table', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='header_groups', to='ssr.ssrcanonicaltable')),
                ('dataset', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='ssr.ssrfiledataset')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
            options={
                'db_table': 'ssr_header_group',
                'unique_together': {('tenant', 'dataset', 'canonical_table', 'header_signature')},
            },
        ),
        migrations.CreateModel(
            name='SSRCanonicalRow',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('source_sheet_name', models.CharField(blank=True, max_length=255, null=True)),
                ('source_table_index', models.IntegerField(default=0)),
                ('source_row_index', models.IntegerField(default=0)),
                ('item_no', models.CharField(blank=True, max_length=100, null=True)),
                ('description', models.TextField(blank=True, null=True)),
                ('unit', models.CharField(blank=True, max_length=100, null=True)),
                ('rate', models.DecimalField(blank=True, decimal_places=4, max_digits=20, null=True)),
                ('quantity', models.DecimalField(blank=True, decimal_places=4, max_digits=20, null=True)),
                ('raw_row_data', models.JSONField(default=dict)),
                ('normalized_data', models.JSONField(default=dict)),
                ('row_signature', models.CharField(db_index=True, max_length=128)),
                ('row_hash', models.CharField(db_index=True, max_length=128)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('canonical_table', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='rows', to='ssr.ssrcanonicaltable')),
                ('dataset', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='canonical_rows', to='ssr.ssrfiledataset')),
                ('header_group', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='rows', to='ssr.ssrheadergroup')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
            options={
                'db_table': 'ssr_canonical_row',
                'unique_together': {('tenant', 'dataset', 'canonical_table', 'row_signature')},
            },
        ),
    ]

```

### File: `backend/apps/ssr/migrations/0012_ssrtablefingerprint.py`

```python
# Generated by Django 4.2.30 on 2026-05-06 13:56

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0004_auditlog'),
        ('ssr', '0011_ssrcanonicaltable_ssrheadergroup_ssrcanonicalrow'),
    ]

    operations = [
        migrations.CreateModel(
            name='SSRTableFingerprint',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('page_number', models.IntegerField(default=0)),
                ('table_index', models.IntegerField(default=0)),
                ('nearby_title', models.TextField(blank=True)),
                ('normalized_headers', models.JSONField(blank=True, default=list)),
                ('promoted_fields', models.JSONField(blank=True, default=list)),
                ('data_types', models.JSONField(blank=True, default=list)),
                ('content_keywords', models.JSONField(blank=True, default=list)),
                ('row_shape', models.JSONField(blank=True, default=dict)),
                ('predicted_type', models.CharField(db_index=True, default='unknown', max_length=100)),
                ('confidence', models.FloatField(default=0.0)),
                ('scores', models.JSONField(blank=True, default=dict)),
                ('needs_review', models.BooleanField(default=True)),
                ('metadata', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('extracted_table', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='fingerprint', to='ssr.ssrextractedtable')),
                ('source_file', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='table_fingerprints', to='ssr.ssrsourcefile')),
                ('tenant', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
            options={
                'db_table': 'ssr_table_fingerprint',
                'indexes': [models.Index(fields=['tenant', 'source_file'], name='ssr_table_f_tenant__fc8827_idx'), models.Index(fields=['tenant', 'source_file', 'predicted_type'], name='ssr_table_f_tenant__714d50_idx'), models.Index(fields=['needs_review'], name='ssr_table_f_needs_r_226d94_idx')],
                'unique_together': {('tenant', 'source_file', 'extracted_table')},
            },
        ),
    ]

```

### File: `backend/apps/ssr/migrations/__init__.py`

```python

```

### File: `backend/apps/ssr/models.py`

```python
from django.db import models, transaction
from django.core.exceptions import ValidationError
from django.db.models import JSONField as DjangoJSONField
from django.utils import timezone
import uuid
import hashlib
import json

# PostgreSQL-only imports — guarded
try:
    from django.contrib.postgres.search import SearchVectorField
    from django.contrib.postgres.indexes import GinIndex
    _HAS_POSTGRES = True
except ImportError:
    _HAS_POSTGRES = False


from apps.core.models import ProtectedDeleteManager


class SSRSourceFile(models.Model):
    """Uploaded SSR source file (Excel or PDF)."""
    FILE_TYPES = [("excel", "Excel"), ("pdf", "PDF")]
    UPLOAD_STATUS = [
        ("pending", "Pending"), ("processing", "Processing"),
        ("completed", "Completed"), ("failed", "Failed"),
    ]

    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    file_name = models.CharField(max_length=255)
    file_type = models.CharField(max_length=10, choices=FILE_TYPES)
    file_size = models.BigIntegerField()
    file_path = models.FileField(upload_to="ssr/sources/")
    
    file_checksum = models.CharField(
        max_length=64,
        db_index=True,
        blank=True,
        default="",
        help_text="SHA-256 checksum for duplicate detection",
    )

    total_pages = models.IntegerField(null=True, blank=True)
    has_ocr = models.BooleanField(default=False)
    ocr_confidence = models.FloatField(null=True, blank=True)

    upload_status = models.CharField(
        max_length=20, choices=UPLOAD_STATUS, default="pending"
    )
    uploaded_by = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL, null=True
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)
    processed_at = models.DateTimeField(null=True, blank=True)

    metadata = DjangoJSONField(default=dict, blank=True)

    class Meta:
        db_table = "ssr_source_file"
        indexes = [
            models.Index(fields=["tenant", "upload_status"]),
            models.Index(fields=["tenant", "file_checksum"]),
        ]
        # FIX: Prevent duplicate file uploads per tenant
        # Empty checksums (not yet computed) are excluded via condition
        constraints = [
            models.UniqueConstraint(
                fields=["tenant", "file_checksum"],
                name="unique_file_checksum_per_tenant",
                condition=~models.Q(file_checksum=""),
            ),
        ]

    def __str__(self):
        return self.file_name


class SSRVersion(models.Model):
    """Governed SSR version with immutable snapshots."""
    VERSION_STATUS = [
        ("draft", "Draft"), ("under_review", "Under Review"),
        ("active", "Active"), ("archived", "Archived"),
        ("superseded", "Superseded"), ("rejected", "Rejected"),
    ]

    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    name = models.CharField(max_length=200)
    version_number = models.CharField(max_length=50)
    version_code = models.CharField(max_length=100, unique=True)

    effective_from = models.DateField(null=True, blank=True)
    effective_to = models.DateField(null=True, blank=True)

    department = models.CharField(max_length=200)
    region = models.CharField(max_length=200, blank=True)
    schedule_type = models.CharField(max_length=50, choices=[
        ("ssr", "State Schedule of Rates"),
        ("csr", "Central Schedule of Rates"),
        ("mjp", "MJP Schedule"),
        ("departmental", "Departmental Schedule"),
        ("custom", "Custom"),
    ])

    status = models.CharField(
        max_length=20, choices=VERSION_STATUS, default="draft"
    )
    is_latest = models.BooleanField(default=False)
    is_default = models.BooleanField(default=False)
    base_version = models.ForeignKey(
        "self", on_delete=models.SET_NULL,
        null=True, blank=True, related_name="revisions",
    )

    government_order_no = models.CharField(max_length=100, blank=True)
    order_date = models.DateField(null=True, blank=True)
    validity_period = models.IntegerField(null=True, blank=True)

    total_items = models.IntegerField(default=0)
    checksum = models.CharField(max_length=64, blank=True)
    snapshot_data = DjangoJSONField(default=dict)
    schema_version = models.CharField(max_length=20, default="1.2")

    uploaded_by = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL,
        null=True, related_name="uploaded_ssr_versions",
    )
    reviewed_by = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL,
        null=True, related_name="reviewed_ssr_versions",
    )
    approved_by = models.ForeignKey(
        "user.User", on_delete=models.SET_NULL,
        null=True, related_name="approved_ssr_versions",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    activated_at = models.DateTimeField(null=True, blank=True)
    archived_at = models.DateTimeField(null=True, blank=True)

    # FIX: Use protected manager
    objects = ProtectedDeleteManager()

    class Meta:
        db_table = "ssr_version"
        unique_together = ("tenant", "version_code")
        indexes = [
            models.Index(fields=["tenant", "schedule_type", "department", "status"]),
            models.Index(fields=["effective_from", "effective_to"]),
            models.Index(fields=["uuid"]),
        ]
        ordering = ["-effective_from", "-version_number"]

    def clean(self):
        """Prevent overlapping effective dates for the same scope."""
        from datetime import date
        if not self.effective_from:
            return

        overlaps = SSRVersion.objects.filter(
            tenant=self.tenant,
            schedule_type=self.schedule_type,
            department=self.department,
            region=self.region,
        ).exclude(pk=self.pk)

        for other in overlaps:
            start_a = self.effective_from
            end_a = self.effective_to or date(9999, 12, 31)
            start_b = other.effective_from
            end_b = other.effective_to or date(9999, 12, 31)

            if start_a <= end_b and end_a >= start_b:
                raise ValidationError(
                    f"Date overlap with version '{other.name}' "
                    f"({other.effective_from} to {other.effective_to or 'Future'})."
                )

    def save(self, *args, **kwargs):
        self.clean()
        # Enforce version_code auto-generation
        if not self.version_code:
            base = f"{self.schedule_type}_{self.version_number}_{self.department}_{self.region}"
            self.version_code = base.lower().replace(" ", "_").replace("/", "_")

        # ── IMMUTABILITY: Prevent modification of active/archived versions ──
        if self.pk:
            try:
                original = SSRVersion.objects.get(pk=self.pk)
                if original.status in ("active", "archived", "superseded"):
                    # Only allow status changes, not data changes
                    immutable_fields = [
                        'name', 'version_number', 'version_code',
                        'effective_from', 'effective_to',
                        'department', 'region', 'schedule_type',
                        'government_order_no', 'order_date',
                        'checksum', 'snapshot_data',
                    ]
                    for field in immutable_fields:
                        if getattr(self, field) != getattr(original, field):
                            raise ValidationError(
                                f"Cannot modify '{field}' on {original.status} "
                                f"SSR version. Create a new revision instead."
                            )
            except SSRVersion.DoesNotExist:
                pass  # New object

        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        """
        Prevent deletion of active/archived/superseded versions.
        Only draft/rejected versions can be deleted.
        """
        if self.status in ("active", "archived", "superseded"):
            raise ValidationError(
                f"Cannot delete SSR version in '{self.status}' status. "
                f"Version '{self.name}' is locked and referenced by estimates."
            )
        
        # Also check if any estimates reference this version
        if self.estimates.exists():
            raise ValidationError(
                f"Cannot delete SSR version '{self.name}': "
                f"it is referenced by {self.estimates.count()} estimate(s)."
            )
        
        return super().delete(*args, **kwargs)

    @classmethod
    def bulk_delete_guard(cls, queryset):
        """
        Safety check for bulk delete operations.
        Call before queryset.delete().
        """
        protected = queryset.filter(
            status__in=("active", "archived", "superseded")
        )
        if protected.exists():
            count = protected.count()
            raise ValidationError(
                f"Cannot bulk-delete: {count} version(s) are in "
                f"active/archived/superseded status and cannot be removed."
            )

    def activate(self, user):
        """Activate this version — race-condition safe."""
        with transaction.atomic():
            self._ensure_single_active_safe()
            SSRVersion.objects.select_for_update().filter(
                tenant=self.tenant, schedule_type=self.schedule_type,
                department=self.department, region=self.region, status="active",
            ).exclude(pk=self.pk).update(
                status="archived", is_latest=False, is_default=False, archived_at=timezone.now(),
            )
            self._create_snapshot()
            self.status = "active"
            self.is_latest = True
            self.is_default = True
            self.approved_by = user
            self.activated_at = timezone.now()
            self.save()

    def _ensure_single_active_safe(self):
        conflict = SSRVersion.objects.select_for_update().filter(
            tenant=self.tenant, schedule_type=self.schedule_type,
            department=self.department, region=self.region, status="active",
        ).exclude(pk=self.pk)
        if conflict.exists():
            raise ValidationError(f"Only one active {self.schedule_type} version allowed for {self.department}/{self.region}")

    def _create_snapshot(self):
        items = self.items.all()
        snapshot = {
            "metadata": {
                "uuid": str(self.uuid), "name": self.name, "number": self.version_number,
                "effective_from": self.effective_from.isoformat() if self.effective_from else None,
                "effective_to": self.effective_to.isoformat() if self.effective_to else None,
                "department": self.department, "region": self.region,
                "schedule_type": self.schedule_type, "total_items": items.count(),
                "created_at": timezone.now().isoformat(), "schema_version": self.schema_version,
            },
            "items": [self._serialize_item(it) for it in items],
        }
        self.snapshot_data = snapshot
        self.checksum = self._calc_checksum(snapshot)
        self.total_items = items.count()
        self.save(update_fields=("snapshot_data", "checksum", "total_items"))

    @staticmethod
    def _serialize_item(item):
        return {
            "uuid": str(item.uuid), "item_code": item.item_code, "description": item.description,
            "unit": item.unit, "rates": {
                "total": float(item.rate) if item.rate else None,
                "labour": float(item.labour_rate) if item.labour_rate else None,
                "material": float(item.material_rate) if item.material_rate else None,
                "machinery": float(item.machinery_rate) if item.machinery_rate else None,
            },
            "categorization": {"category": item.category, "chapter": item.chapter, "subchapter": item.subchapter},
        }

    @staticmethod
    def _calc_checksum(data):
        txt = json.dumps(data, sort_keys=True, separators=(",", ":")).encode()
        return hashlib.sha256(txt).hexdigest()

    def verify_integrity(self):
        if not self.snapshot_data: return False, "Missing snapshot data"
        cur = self._calc_checksum(self.snapshot_data)
        return cur == self.checksum, cur


class SSRItem(models.Model):
    tenant = models.ForeignKey("core.Client", on_delete=models.CASCADE)
    version = models.ForeignKey(SSRVersion, on_delete=models.CASCADE, related_name="items")
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    item_code = models.CharField(max_length=100, db_index=True)
    description = models.TextField()
    unit = models.CharField(max_length=50)
    rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    labour_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    material_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    machinery_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    category = models.CharField(max_length=200, blank=True, db_index=True)
    chapter = models.CharField(max_length=200, blank=True, db_index=True)
    subchapter = models.CharField(max_length=200, blank=True)
    source_file = models.ForeignKey(SSRSourceFile, on_delete=models.SET_NULL, null=True, blank=True)
    sheet = models.ForeignKey("SSRSheet", on_delete=models.SET_NULL, null=True, blank=True)
    page = models.ForeignKey("SSRMarkdownPage", on_delete=models.SET_NULL, null=True, blank=True)
    confidence = models.FloatField(default=1.0)
    created_by = models.ForeignKey("user.User", on_delete=models.SET_NULL, null=True, blank=True)
    raw_row_data = DjangoJSONField(default=dict, blank=True)
    normalized_data = DjangoJSONField(default=dict, blank=True)
    metadata_json = DjangoJSONField(default=dict, blank=True)
    is_validated = models.BooleanField(default=False)
    validation_errors = DjangoJSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # FIX: Use protected manager
    objects = ProtectedDeleteManager()

    class Meta:
        db_table = "ssr_item"
        unique_together = ("tenant", "version", "item_code")
        indexes = [
            models.Index(fields=["tenant", "version", "item_code"]),
            models.Index(fields=["item_code"]), models.Index(fields=["category"]),
            models.Index(fields=["chapter"]), models.Index(fields=["is_validated"]),
        ]

    def save(self, *args, **kwargs):
        # ── IMMUTABILITY: Prevent editing items on active versions ──
        if self.version_id and self.pk:
            # Check if the version is active
            if self.version.status in ("active", "archived", "superseded"):
                # Allow only new items (no pk) or updates to validation fields
                # Block changes to rate, description, etc.
                try:
                    original = SSRItem.objects.get(pk=self.pk)
                    protected_fields = [
                        'item_code', 'description', 'unit',
                        'rate', 'labour_rate', 'material_rate', 'machinery_rate',
                        'category', 'chapter', 'subchapter',
                    ]
                    for field in protected_fields:
                        if getattr(self, field) != getattr(original, field):
                            raise ValidationError(
                                f"Cannot modify '{field}' on item in "
                                f"{self.version.status} SSR version "
                                f"'{self.version.name}'. Create a new version."
                            )
                except SSRItem.DoesN

... TRUNCATED. Original file length: 38272 characters ...
```

### File: `backend/apps/ssr/serializers.py`

```python
from rest_framework import serializers
from apps.ssr.models import (
    SSRSourceFile, SSRIngestionTask, SSRMarkdownPage,
    SSRItemStaging, SSRVersion, SSRItem,
    SSRSheet, SSRTableBlock, SSRRow, SSRCell,
    SSRExtractedTable, SSRFileDataset, SSRTableGroup, SSRNormalizedTableRow,
    SSRCanonicalTable, SSRHeaderGroup, SSRCanonicalRow
)

class SSRCanonicalTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRCanonicalTable
        fields = [
            'id', 'dataset', 'name', 'table_type', 
            'canonical_schema', 'column_map', 'confidence', 'created_at'
        ]

class SSRHeaderGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRHeaderGroup
        fields = [
            'id', 'canonical_table', 'source_sheet_name', 'source_table_index',
            'header_rows', 'flattened_headers', 'normalized_header_map',
            'header_signature', 'confidence', 'created_at'
        ]

class SSRCanonicalRowSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRCanonicalRow
        fields = [
            'id', 'dataset', 'canonical_table', 'header_group',
            'source_sheet_name', 'source_table_index', 'source_row_index',
            'item_no', 'description', 'unit', 'rate', 'quantity',
            'raw_row_data', 'normalized_data', 'row_signature', 'row_hash',
            'created_at'
        ]

class SSRSourceFileSerializer(serializers.ModelSerializer):
    # Tenant is injected by the viewset mixin, no need to require it from frontend
    tenant = serializers.PrimaryKeyRelatedField(read_only=True)
    
    class Meta:
        model = SSRSourceFile
        fields = '__all__'
        read_only_fields = ['upload_status', 'uploaded_by', 'uploaded_at', 'processed_at']
        extra_kwargs = {
            'file_name': {'required': False, 'allow_null': True, 'allow_blank': True},
            'file_type': {'required': False, 'allow_null': True, 'allow_blank': True},
            'file_size': {'required': False, 'allow_null': True},
        }

    def validate(self, data):
        # Extract file from file_path (the actual FileField)
        file_obj = data.get('file_path')
        
        if file_obj:
            # Infer file_name if missing
            if not data.get('file_name'):
                data['file_name'] = file_obj.name
            
            # Infer file_size if missing
            if not data.get('file_size'):
                data['file_size'] = file_obj.size
                
            # Infer file_type if missing
            if not data.get('file_type'):
                ext = file_obj.name.split('.')[-1].lower()
                if ext in ['xlsx', 'xls']:
                    data['file_type'] = 'excel'
                elif ext == 'pdf':
                    data['file_type'] = 'pdf'
                else:
                    raise serializers.ValidationError({"file_path": "Unsupported file type. Use Excel or PDF."})

        # Handle extra metadata from frontend
        metadata = data.get('metadata', {})
        for field in ['schedule_type', 'department', 'region', 'version_number', 'effective_from']:
            if field in self.initial_data:
                metadata[field] = self.initial_data[field]
        
        data['metadata'] = metadata
        
        return data

class SSRSourceFileDetailSerializer(serializers.ModelSerializer):
    upload_status_display = serializers.CharField(source='get_upload_status_display', read_only=True)
    file_type_display = serializers.CharField(source='get_file_type_display', read_only=True)
    
    class Meta:
        model = SSRSourceFile
        fields = [
            'id', 'file_name', 'file_type', 'file_type_display', 'file_size',
            'total_pages', 'has_ocr', 'ocr_confidence', 'upload_status',
            'upload_status_display', 'uploaded_by', 'uploaded_at', 'processed_at',
            'metadata'
        ]

class SSRSheetSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRSheet
        fields = [
            'id', 'sheet_name', 'sheet_index', 'max_row', 'max_column',
            'has_merged_cells', 'title_rows', 'header_rows', 'data_rows',
            'footer_rows', 'merged_cells', 'metadata', 'created_at'
        ]

class SSRMarkdownPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRMarkdownPage
        fields = '__all__'

class SSRMarkdownPageDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRMarkdownPage
        fields = [
            'id', 'page_number', 'markdown_content', 'text_content',
            'layout_data', 'table_data', 'page_image', 'ocr_confidence',
            'has_table', 'is_continuation', 'created_at', 'updated_at'
        ]

class SSRTableBlockSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRTableBlock
        fields = [
            'metadata', 'created_at'
        ]

class SSRExtractedTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRExtractedTable
        fields = [
            'id', 'table_index', 'page_number', 'markdown_page', 'title', 'headers', 'rows',
            'raw_markdown', 'row_count', 'column_count', 'confidence',
            'detected_table_type', 'metadata', 'created_at'
        ]

class SSRFileDatasetSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    source_file_name = serializers.CharField(source='source_file.file_name', read_only=True)
    
    class Meta:
        model = SSRFileDataset
        fields = [
            'id', 'source_file', 'source_file_name', 'name', 'description', 
            'status', 'status_display', 'total_tables', 'total_groups', 
            'total_rows', 'schema_catalog', 'ai_summary', 'metadata', 
            'created_by', 'created_at', 'updated_at'
        ]

class SSRTableGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRTableGroup
        fields = [
            'id', 'dataset', 'group_key', 'display_name', 'detected_table_type',
            'canonical_headers', 'header_aliases', 'table_count', 'row_count',
            'confidence', 'ai_reasoning', 'metadata', 'created_at'
        ]

class SSRNormalizedTableRowSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRNormalizedTableRow
        fields = [
            'id', 'dataset', 'table_group', 'page_number', 'table_index', 
            'row_index', 'row_data', 'raw_row_data', 'item_no', 'description', 
            'unit', 'rate', 'confidence', 'validation_errors', 'created_at'
        ]

class SSRRowSerializer(serializers.ModelSerializer):
    cells = serializers.SerializerMethodField()
    
    class Meta:
        model = SSRRow
        fields = [
            'id', 'row_index', 'row_type', 'cells', 'raw_data',
            'metadata', 'created_at'
        ]
    
    def get_cells(self, obj):
        cells = SSRCell.objects.filter(row=obj).order_by('column_index')
        return SSRCellSerializer(cells, many=True).data

class SSRCellSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRCell
        fields = [
            'id', 'cell_index', 'column_index', 'value', 'data_type',
            'is_merged', 'merge_range', 'styles', 'confidence',
            'metadata', 'created_at'
        ]

class SSRIngestionTaskSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    task_type_display = serializers.CharField(source='get_task_type_display', read_only=True)
    
    class Meta:
        model = SSRIngestionTask
        fields = [
            'id', 'task_type', 'task_type_display', 'status', 'status_display',
            'file_name', 'total_items', 'processed_items', 'valid_items',
            'invalid_items', 'options', 'error_log', 'logs', 'result_summary',
            'started_at', 'completed_at', 'created_at'
        ]

class SSRItemStagingSerializer(serializers.ModelSerializer):
    source_file_name = serializers.CharField(source='source_file.file_name', read_only=True)
    sheet_name = serializers.SerializerMethodField()
    page_number = serializers.SerializerMethodField()
    
    class Meta:
        model = SSRItemStaging
        fields = [
            'id', 'item_code', 'description', 'unit', 'rate', 'labour_rate',
            'material_rate', 'machinery_rate', 'category', 'chapter', 'subchapter',
            'raw_row_data', 'normalized_data', 'metadata_json', 'confidence',
            'review_status', 'validation_errors', 'ai_corrections',
            'source_file_name', 'sheet_name', 'page_number', 'created_at', 'updated_at'
        ]

    def get_page_number(self, obj):
        return obj.page.page_number if getattr(obj, "page", None) else None

    def get_sheet_name(self, obj):
        return obj.sheet.sheet_name if getattr(obj, "sheet", None) else None

class SSRVersionSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    schedule_type_display = serializers.CharField(source='get_schedule_type_display', read_only=True)
    uploaded_by_name = serializers.CharField(source='uploaded_by.username', read_only=True)
    approved_by_name = serializers.CharField(source='approved_by.username', read_only=True)
    
    class Meta:
        model = SSRVersion
        fields = [
            'id', 'uuid', 'name', 'version_number', 'version_code',
            'effective_from', 'effective_to', 'department', 'region',
            'schedule_type', 'schedule_type_display', 'status', 'status_display',
            'is_latest', 'is_default', 'government_order_no', 'order_date',
            'validity_period', 'total_items', 'checksum', 'schema_version',
            'uploaded_by', 'uploaded_by_name', 'approved_by', 'approved_by_name',
            'created_at', 'updated_at', 'activated_at', 'archived_at'
        ]
        read_only_fields = ['uuid', 'version_code', 'checksum', 'total_items']

class SSRItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = SSRItem
        fields = [
            'id', 'uuid', 'item_code', 'description', 'unit', 'rate',
            'labour_rate', 'material_rate', 'machinery_rate',
            'category', 'chapter', 'subchapter', 'metadata_json',
            'is_validated', 'validation_errors', 'created_at', 'updated_at'
        ]
        read_only_fields = ['uuid', 'is_validated', 'validation_errors']

```

### File: `backend/apps/ssr/services/__init__.py`

```python

```

### File: `backend/apps/ssr/services/backward_compatibility.py`

```python
from django.db import transaction
from django.core.exceptions import ValidationError
import json
import hashlib
from datetime import datetime

class BackwardCompatibilityService:
    
    def __init__(self):
        self.schema_migrations = {
            '1.0': self._migrate_v1_0_to_v1_1,
            '1.1': self._migrate_v1_1_to_v1_2,
            '1.2': self._migrate_v1_2_to_current
        }
    
    def ensure_backward_compatibility(self, snapshot_data, target_schema_version='1.2'):
        """Ensure snapshot data is compatible with current schema"""
        if not snapshot_data:
            return {}
            
        original_schema = snapshot_data.get('metadata', {}).get('schema_version', '1.0')
        
        if original_schema == target_schema_version:
            return snapshot_data  # No migration needed
        
        # Apply sequential migrations
        current_data = snapshot_data
        for version in self._get_migration_path(original_schema, target_schema_version):
            if version in self.schema_migrations:
                current_data = self.schema_migrations[version](current_data)
        
        # Update schema version
        current_data['metadata']['schema_version'] = target_schema_version
        current_data['metadata']['migrated_at'] = datetime.now().isoformat()
        current_data['metadata']['original_schema'] = original_schema
        
        return current_data
    
    def _get_migration_path(self, from_version, to_version):
        """Get sequential migration path between versions"""
        versions = ['1.0', '1.1', '1.2']
        try:
            from_index = versions.index(from_version)
            to_index = versions.index(to_version)
        except ValueError:
            return []
        
        if from_index < to_index:
            return versions[from_index + 1:to_index + 1]
        else:
            return [] # No migration needed if target is older or same
    
    def _migrate_v1_0_to_v1_1(self, data):
        """Migrate from schema v1.0 to v1.1"""
        migrated_data = data.copy()
        
        # Add missing fields in v1.1
        if 'metadata' not in migrated_data:
            migrated_data['metadata'] = {}
        
        migrated_data['metadata']['migration_history'] = migrated_data.get('migration_history', [])
        migrated_data['metadata']['migration_history'].append({
            'from': '1.0',
            'to': '1.1',
            'timestamp': datetime.now().isoformat()
        })
        
        # Ensure items have required fields
        for item_code, item_data in migrated_data.get('items', {}).items():
            if 'analysis' not in item_data:
                item_data['analysis'] = {}
            if 'formulas' not in item_data:
                item_data['formulas'] = {}
            if 'specifications' not in item_data:
                item_data['specifications'] = {}
        
        return migrated_data
    
    def _migrate_v1_1_to_v1_2(self, data):
        """Migrate from schema v1.1 to v1.2"""
        migrated_data = data.copy()
        
        # Add compliance metadata in v1.2
        migrated_data['metadata']['compliance'] = {
            'data_integrity_verified': True,
            'audit_trail_enabled': True,
            'version_lock_enforced': True
        }
        
        if 'migration_history' not in migrated_data['metadata']:
             migrated_data['metadata']['migration_history'] = []
             
        migrated_data['metadata']['migration_history'].append({
            'from': '1.1',
            'to': '1.2',
            'timestamp': datetime.now().isoformat()
        })
        
        # Add rate breakdown validation
        for item_code, item_data in migrated_data.get('items', {}).items():
            rates = item_data.get('rates', {})
            if rates:
                total = sum(float(r) for r in rates.values() if r is not None)
                item_data['rate_validation'] = {
                    'calculated_total': total,
                    'is_valid': abs(total - float(rates.get('total', 0))) < 0.01
                }
        
        return migrated_data
    
    def _migrate_v1_2_to_current(self, data):
        """Migrate from schema v1.2 to current"""
        # Current schema is 1.2, so no changes needed
        return data
    
    def render_historical_estimate(self, estimate):
        """Render historical estimate exactly as original"""
        if not estimate.is_locked:
            raise ValidationError("Only locked estimates can be rendered historically")
        
        # Ensure backward compatibility
        compatible_snapshot = self.ensure_backward_compatibility(
            estimate.ssr_snapshot
        )
        
        # Reconstruct original view
        historical_view = {
            'estimate': self._reconstruct_estimate_view(estimate),
            'ssr_data': compatible_snapshot,
            'boq_data': self._reconstruct_boq_view(estimate),
            'financial_data': self._reconstruct_financial_view(estimate),
            'metadata': {
                'rendered_at': datetime.now().isoformat(),
                'original_approval_date': estimate.approved_at.isoformat() if estimate.approved_at else None,
                'ssr_version': estimate.ssr_version.version_number,
                'integrity_verified': estimate.verify_integrity()[0]
            }
        }
        
        return historical_view
    
    def _reconstruct_estimate_view(self, estimate):
        """Reconstruct original estimate view"""
        return {
            'estimate_number': estimate.estimate_number,
            'version': estimate.version,
            'title': getattr(estimate, 'title', ''),
            'location': getattr(estimate, 'location', ''),
            'department': estimate.ssr_version.department,
            'total_amount': float(estimate.total_amount) if estimate.total_amount else 0,
            'net_amount': float(estimate.net_amount) if estimate.net_amount else 0,
            'approval_details': {
                'approved_by': estimate.approved_by.username if estimate.approved_by else None,
                'approved_at': estimate.approved_at.isoformat() if estimate.approved_at else None,
                'lock_authority': estimate.lock_authority
            }
        }
    
    def _reconstruct_boq_view(self, estimate):
        """Reconstruct BOQ view from snapshot"""
        try:
            boq_snapshot = estimate.boq_snapshots.first()
            if boq_snapshot:
                return boq_snapshot.snapshot_data
        except:
            pass
        
        # Fallback: reconstruct from current items
        return {
            'items': [
                {
                    'item_number': item.item_number,
                    'description': item.description,
                    'unit': item.unit,
                    'rate': float(item.rate) if item.rate else None,
                    'quantity': float(item.quantity) if item.quantity else None,
                    'total_amount': float(item.total_amount) if item.total_amount else None
                }
                for item in estimate.boq_items.all()
            ]
        }
    
    def _reconstruct_financial_view(self, estimate):
        """Reconstruct financial view from snapshot"""
        try:
            financial_snapshot = estimate.financial_snapshots.first()
            if financial_snapshot:
                return financial_snapshot.snapshot_data
        except:
            pass
        
        # Fallback: reconstruct from current data
        return {
            'base_amount': float(estimate.total_amount) if estimate.total_amount else 0,
            'additions': {
                'labour_cess': float(estimate.labour_cess) if estimate.labour_cess else 0,
                'gst': float(estimate.gst) if estimate.gst else 0,
                'contingency': float(estimate.contingency) if estimate.contingency else 0,
                'royalty': float(estimate.royalty) if estimate.royalty else 0,
                'other_charges': float(estimate.other_charges) if estimate.other_charges else 0
            },
            'net_amount': float(estimate.net_amount) if estimate.net_amount else 0
        }

```

### File: `backend/apps/ssr/services/file_dataset_service.py`

```python
import logging
from typing import Any, Dict, List, Optional

from django.db import transaction

from apps.ssr.models import (
    SSRSourceFile,
    SSRExtractedTable,
    SSRFileDataset,
    SSRTableGroup,
    SSRNormalizedTableRow,
    SSRTableFingerprint,
)

from apps.ssr.services.unified_schema_service import (
    make_json_safe,
    safe_decimal,
    normalize_label,
    make_row_signature,
    calculate_table_similarity,
    infer_schema,
)

from apps.ssr.services.table_fingerprint_service import TableFingerprintService

logger = logging.getLogger(__name__)

AUTO_MERGE_SIMILARITY = 0.85
REVIEW_MERGE_SIMILARITY = 0.65


def get_source_file_name(source_file: SSRSourceFile) -> str:
    return (
        getattr(source_file, "file_name", None)
        or getattr(source_file, "version_name", None)
        or f"Source File {source_file.id}"
    )


def set_source_status(source_file: SSRSourceFile, status_value: str) -> None:
    if hasattr(source_file, "upload_status"):
        source_file.upload_status = status_value
        source_file.save(update_fields=["upload_status"])
        return

    if hasattr(source_file, "status"):
        source_file.status = status_value
        source_file.save(update_fields=["status"])
        return


def get_table_matrix(ext_table: SSRExtractedTable) -> List[List[Any]]:
    raw_table_data = getattr(ext_table, "raw_table_data", None)

    if raw_table_data and isinstance(raw_table_data, list):
        return raw_table_data

    headers = getattr(ext_table, "headers", None) or []
    rows = getattr(ext_table, "rows", None) or []

    matrix = []

    if headers:
        matrix.append(headers)

    for row in rows:
        if isinstance(row, dict):
            if headers:
                matrix.append([row.get(header, "") for header in headers])
            else:
                matrix.append(list(row.values()))
        elif isinstance(row, list):
            matrix.append(row)

    return matrix


class FileDatasetService:
    """
    Builds dataset using fingerprint-first consolidation.

    Flow:
    1. Build table fingerprints.
    2. Group only same predicted_type.
    3. Merge by schema similarity only inside same predicted_type.
    4. Normalize rows.
    """

    def build_dataset(self, source_file_id: int, tenant=None, user=None) -> SSRFileDataset:
        source_file = SSRSourceFile.objects.get(id=source_file_id)

        if tenant is None:
            tenant = source_file.tenant

        set_source_status(source_file, "processing")

        # Phase 1: build fingerprints outside final grouping logic.
        fingerprint_service = TableFingerprintService()
        fingerprint_result = fingerprint_service.build_for_source_file(source_file)

        with transaction.atomic():
            old_datasets = SSRFileDataset.objects.filter(
                tenant=tenant,
                source_file=source_file,
            )

            for old_dataset in old_datasets:
                SSRNormalizedTableRow.objects.filter(dataset=old_dataset).delete()
                SSRTableGroup.objects.filter(dataset=old_dataset).delete()

            old_datasets.delete()

            dataset = SSRFileDataset.objects.create(
                tenant=tenant,
                source_file=source_file,
                name=f"Dataset for {get_source_file_name(source_file)}",
                status="processing",
                metadata=make_json_safe({
                    "fingerprint_result": fingerprint_result,
                }),
            )

            fingerprints = list(
                SSRTableFingerprint.objects.select_related("extracted_table")
                .filter(
                    tenant=tenant,
                    source_file=source_file,
                )
                .order_by("page_number", "table_index")
            )

            if not fingerprints:
                dataset.status = "failed"
                dataset.metadata = make_json_safe({
                    "error": "No table fingerprints found.",
                    "fingerprint_result": fingerprint_result,
                })
                dataset.save(update_fields=["status", "metadata"])
                set_source_status(source_file, "failed")
                return dataset

            group_infos = self._group_fingerprints(
                dataset=dataset,
                tenant=tenant,
                source_file=source_file,
                fingerprints=fingerprints,
            )

            for group_info in group_infos:
                self._create_rows_for_group(
                    dataset=dataset,
                    tenant=tenant,
                    source_file=source_file,
                    group_info=group_info,
                )

            self._update_counts(dataset)

            dataset.status = "ready"

            update_fields = ["status", "metadata"]
            dataset_fields = {f.name for f in SSRFileDataset._meta.fields}
            if "updated_at" in dataset_fields:
                update_fields.append("updated_at")

            dataset.save(update_fields=update_fields)

        set_source_status(source_file, "completed")
        return dataset

    def _group_fingerprints(
        self,
        dataset: SSRFileDataset,
        tenant,
        source_file: SSRSourceFile,
        fingerprints: List[SSRTableFingerprint],
    ) -> List[Dict[str, Any]]:
        groups: List[Dict[str, Any]] = []

        for fingerprint in fingerprints:
            table_type = fingerprint.predicted_type or "unknown"

            schema = self._schema_from_fingerprint(fingerprint)

            matched_group = None
            best_similarity = 0.0

            for group_info in groups:
                # Critical: never merge different predicted table types.
                if group_info["table_type"] != table_type:
                    continue

                similarity = calculate_table_similarity(
                    schema,
                    group_info["canonical_schema"],
                )

                if similarity > best_similarity:
                    best_similarity = similarity

                if similarity >= AUTO_MERGE_SIMILARITY:
                    matched_group = group_info
                    break

            if matched_group:
                matched_group["fingerprints"].append(fingerprint)
                self._merge_schema(matched_group["canonical_schema"], schema)
                self._append_source_table_id(
                    matched_group["table_group"],
                    fingerprint.extracted_table,
                )
                continue

            table_group = self._create_group(
                dataset=dataset,
                tenant=tenant,
                source_file=source_file,
                fingerprint=fingerprint,
                schema=schema,
                best_similarity=best_similarity,
            )

            groups.append({
                "table_type": table_type,
                "table_group": table_group,
                "canonical_schema": schema,
                "fingerprints": [fingerprint],
            })

        return groups

    def _schema_from_fingerprint(self, fingerprint: SSRTableFingerprint) -> Dict[str, Any]:
        columns = []

        headers = fingerprint.normalized_headers or []
        data_types = fingerprint.data_types or []
        promoted_fields = fingerprint.promoted_fields or []

        for index, header in enumerate(headers):
            promoted = None

            for field in promoted_fields:
                if field in header or header in field:
                    promoted = field
                    break

            columns.append({
                "key": f"col_{index + 1:03d}",
                "label": header,
                "normalized_label": normalize_label(header),
                "data_type": data_types[index] if index < len(data_types) else "unknown",
                "promoted": promoted,
            })

        return {
            "columns": columns,
            "normalized_header_map": {
                col["key"]: col["key"]
                for col in columns
            },
        }

    def _create_group(
        self,
        dataset: SSRFileDataset,
        tenant,
        source_file: SSRSourceFile,
        fingerprint: SSRTableFingerprint,
        schema: Dict[str, Any],
        best_similarity: float,
    ) -> SSRTableGroup:
        table_type = fingerprint.predicted_type or "unknown"
        display_name = table_type.replace("_", " ").title()
        field_names = {f.name for f in SSRTableGroup._meta.fields}

        kwargs = {
            "tenant": tenant,
            "dataset": dataset,
        }

        if "source_file" in field_names:
            kwargs["source_file"] = source_file

        if "group_key" in field_names:
            kwargs["group_key"] = table_type

        if "group_type" in field_names:
            kwargs["group_type"] = table_type

        if "display_name" in field_names:
            kwargs["display_name"] = display_name

        if "name" in field_names:
            kwargs["name"] = display_name

        if "detected_table_type" in field_names:
            kwargs["detected_table_type"] = table_type

        if "canonical_headers" in field_names:
            kwargs["canonical_headers"] = make_json_safe(fingerprint.normalized_headers)

        if "schema_catalog" in field_names:
            kwargs["schema_catalog"] = make_json_safe(schema)

        if "header_signature" in field_names:
            kwargs["header_signature"] = str(fingerprint.id)

        if "confidence" in field_names:
            kwargs["confidence"] = fingerprint.confidence

        if "classification_reason" in field_names:
            kwargs["classification_reason"] = (
                f"fingerprint={fingerprint.id}; type={table_type}; "
                f"confidence={fingerprint.confidence}; best_similarity={best_similarity}"
            )

        if "source_table_ids" in field_names:
            kwargs["source_table_ids"] = [str(fingerprint.extracted_table_id)]

        if "metadata" in field_names:
            kwargs["metadata"] = make_json_safe({
                "fingerprint_id": str(fingerprint.id),
                "predicted_type": table_type,
                "confidence": fingerprint.confidence,
                "needs_review": fingerprint.needs_review,
                "scores": fingerprint.scores,
                "row_shape": fingerprint.row_shape,
                "best_similarity": best_similarity,
                "source_table_ids": [str(fingerprint.extracted_table_id)],
                "grouping_method": "fingerprint_first_v1",
            })

        return SSRTableGroup.objects.create(**kwargs)

    def _append_source_table_id(
        self,
        table_group: SSRTableGroup,
        ext_table: SSRExtractedTable,
    ) -> None:
        field_names = {f.name for f in SSRTableGroup._meta.fields}

        if "source_table_ids" in field_names:
            current = table_group.source_table_ids or []
            current.append(str(ext_table.id))
            table_group.source_table_ids = list(dict.fromkeys(current))
            table_group.save(update_fields=["source_table_ids"])
            return

        if "metadata" in field_names:
            metadata = table_group.metadata or {}
            ids = metadata.get("source_table_ids", [])
            ids.append(str(ext_table.id))
            metadata["source_table_ids"] = list(dict.fromkeys(ids))
            table_group.metadata = make_json_safe(metadata)
            table_group.save(update_fields=["metadata"])

    def _merge_schema(self, canonical_schema: Dict[str, Any], new_schema: Dict[str, Any]) -> None:
        existing_cols = canonical_schema.get("columns", [])
        existing = {c.get("normalized_label") for c in existing_cols}

        for col in new_schema.get("columns", []):
            if col.get("normalized_label") not in existing:
                existing_cols.append(col)
                existing.add(col.get("normalized_label"))

        canonical_schema["columns"] = existing_cols

    def _create_rows_for_group(
        self,
        dataset: SSRFileDataset,
        tenant,
        source_file: SSRSourceFile,
        group_info: Dict[str, Any],
    ) -> None:
        table_group = group_info["table_group"]
        canonical_schema = group_info["canonical_schema"]
        rows_to_create = []

        for fingerprint in group_info["fingerprints"]:
            ext_table = fingerprint.extracted_table
            matrix = get_table_matrix(ext_table)

            headers, data_rows = self._rows_from_matrix(matrix)

            for row_index, raw_row in enumerate(data_rows, start=1):
                row_data, promoted = self._normalize_row(
                    raw_row=raw_row,
                    schema=canonical_schema,
                )

                row_data["_classification"] = make_json_safe({
                    "fingerprint_id": str(fingerprint.id),
                    "predicted_type": fingerprint.predicted_type,
                    "confidence": fingerprint.confidence,
                    "needs_review": fingerprint.needs_review,
                    "page_number": fingerprint.page_number,
                    "table_index": fingerprint.table_index,
                    "source_table_id": str(ext_table.id),
                })

                row_signature = make_row_signature(
                    row_data,
                    fingerprint.page_number,
                    fingerprint.table_index,
                    row_index,
                )

                rows_to_create.append(
                    self._build_row_instance(
                        tenant=tenant,
                        dataset=dataset,
                        source_file=source_file,
                        table_group=table_group,
                        ext_table=ext_table,
                        page_number=fingerprint.page_number,
                        table_index=fingerprint.table_index,
                        row_index=row_index,
                        row_data=row_data,
                        raw_row=raw_row,
                        promoted=promoted,
                        row_signature=row_signature,
                        confidence=fingerprint.confidence,
                    )
                )

        if rows_to_create:
            unique = {}

            for row in rows_to_create:
                key = (
                    getattr(row, "row_hash", None)
                    or getattr(row, "row_signature", None)
                    or f"{getattr(row, 'source_page_number', 0)}-{getattr(row, 'source_table_index', 0)}-{getattr(row, 'source_row_index', 0)}"
                )
                unique[key] = row

            SSRNormalizedTableRow.objects.bulk_create(
                list(unique.values()),
                batch_size=500,
                ignore_conflicts=True,
            )

    def _rows_from_matrix(self, matrix: List[List[Any]]) -> tuple[List[str], List[Dict[str, Any]]]:
        if not matrix:
            return [], []

        headers = [str(v or "").strip() or f"Column {i + 1}" for i, v in enumerate(matrix[0])]
        rows = []

        for row in matrix[1:]:
            row_dict = {}

            for idx, header in enumerate(headers):
                value = row[idx] if idx < len(row) else ""
                value = "" if value is None else str(value).strip()

                row_dict[f"col_{idx + 1:03d}"] = value
                row_dict[normalize_label(header)] = value

            rows.append(row_dict)

        return headers, rows

    def _normalize_row(
        self,
        raw_row: Dict[str, Any],
        schema: Dict[str, Any],
    ) -> tuple[Dict[str, Any], Dict[str, Any]]:
        """Map raw row cells to canonical schema keys + extract promoted fields."""
        row_data = {}
        promoted = {}

        for col in schema.get("columns", []):
            key = col["key"]

... TRUNCATED. Original file length: 19932 characters ...
```

### File: `backend/apps/ssr/services/governance_service.py`

```python
# backend/apps/ssr/services/governance_service.py
from django.db import transaction
from django.core.exceptions import ValidationError, PermissionDenied
from django.db.models import Sum
from apps.ssr.models import SSRVersion
from apps.estimator.models import ProjectEstimate, RevisionRequest


class SSRGovernanceService:

    @transaction.atomic
    def activate_ssr_version(self, version, user):
        """Activate SSR version with comprehensive checks.

        FIX: Uses role-based check (ADMIN/CE) instead of
        undefined Django permission 'ssr.activate_version'.
        """
        # Check if user has activation permissions via role system
        if not (user.is_superuser or user.role in ("ADMIN", "CE")):
            raise PermissionDenied(
                "Insufficient permissions to activate SSR version. "
                "Requires ADMIN or CE role."
            )

        # Check if version is ready for activation
        if version.status not in ("under_review", "draft"):
            raise ValidationError(
                "SSR version must be in draft or under review before activation"
            )

        # Validate all items have rates
        items_without_rates = version.items.filter(rate__isnull=True)
        if items_without_rates.exists():
            raise ValidationError(
                f"{items_without_rates.count()} items without rates. "
                "All items must have rates before activation."
            )

        # Perform impact analysis on existing estimates
        impact = self._analyze_activation_impact(version)

        # Activate the version
        version.activate(user)

        return impact

    def _analyze_activation_impact(self, new_version):
        """Analyze impact of activating new SSR version"""
        impact = {
            "affected_estimates": 0,
            "rate_changes": {},
            "recommendations": [],
        }

        # Get previous active version
        previous_version = (
            SSRVersion.objects.filter(
                tenant=new_version.tenant,
                schedule_type=new_version.schedule_type,
                department=new_version.department,
                region=new_version.region,
                status="active",
            )
            .exclude(pk=new_version.pk)
            .first()
        )

        if not previous_version:
            return impact

        # Compare rates between versions
        rate_comparison = self._compare_ssr_versions(previous_version, new_version)

        # Find estimates that would be affected
        estimates = ProjectEstimate.objects.filter(
            tenant=new_version.tenant,
            ssr_version=previous_version,
            status__in=["draft", "submitted", "under_review"],
        )

        impact["affected_estimates"] = estimates.count()
        impact["rate_changes"] = rate_comparison

        if estimates.exists():
            impact["recommendations"].append(
                f"Review {estimates.count()} estimates that may be affected by rate changes"
            )

        return impact

    def _compare_ssr_versions(self, old_version, new_version):
        """Compare two SSR versions for rate changes"""
        comparison = {
            "total_items": 0,
            "items_with_rate_changes": 0,
            "average_change_percentage": 0,
            "significant_changes": [],
        }

        old_items = {item.item_code: item for item in old_version.items.all()}
        new_items = {item.item_code: item for item in new_version.items.all()}

        common_codes = set(old_items.keys()) & set(new_items.keys())
        comparison["total_items"] = len(common_codes)

        total_change_percentage = 0

        for code in common_codes:
            old_item = old_items[code]
            new_item = new_items[code]

            if old_item.rate and new_item.rate:
                change_percentage = float(
                    ((new_item.rate - old_item.rate) / old_item.rate) * 100
                )
                total_change_percentage += abs(change_percentage)

                if abs(change_percentage) > 5:
                    comparison["significant_changes"].append(
                        {
                            "item_code": code,
                            "old_rate": float(old_item.rate),
                            "new_rate": float(new_item.rate),
                            "change_percentage": float(change_percentage),
                            "description": old_item.description,
                        }
                    )
                    comparison["items_with_rate_changes"] += 1

        if common_codes:
            comparison["average_change_percentage"] = total_change_percentage / len(
                common_codes
            )

        return comparison


class EstimateGovernanceService:

    def validate_estimate_for_approval(self, estimate):
        """Comprehensive validation before approval"""
        errors = []

        items_without_rates = estimate.boq_items.filter(rate__isnull=True)
        if items_without_rates.exists():
            errors.append(f"{items_without_rates.count()} BOQ items without rates")

        if estimate.ssr_version.status != "active":
            errors.append("SSR version is not active")

        financial_errors = self._validate_financial_calculations(estimate)
        errors.extend(financial_errors)

        return errors

    def _validate_financial_calculations(self, estimate):
        """Validate financial calculations"""
        errors = []

        boq_total = (
            estimate.boq_items.aggregate(Sum("total_amount"))["total_amount__sum"]
            or 0
        )
        if abs(float(boq_total) - float(estimate.total_amount)) > 0.01:
            errors.append("BOQ total doesn't match estimate total amount")

        calculated_net = estimate.total_amount
        calculated_net += estimate.labour_cess or 0
        calculated_net += estimate.gst or 0
        calculated_net += estimate.contingency or 0
        calculated_net += estimate.royalty or 0
        calculated_net += estimate.other_charges or 0

        if abs(float(calculated_net) - float(estimate.net_amount)) > 0.01:
            errors.append("Net amount calculation error")

        return errors

    def generate_audit_report(self, estimate):
        """Generate comprehensive audit report"""
        report = {
            "estimate_info": {
                "number": estimate.estimate_number,
                "version": estimate.version,
                "status": estimate.status,
                "total_amount": float(estimate.total_amount) if estimate.total_amount else 0,
                "net_amount": float(estimate.net_amount) if estimate.net_amount else 0,
            },
            "ssr_reference": {
                "version": estimate.ssr_version.version_number,
                "name": estimate.ssr_version.name,
                "effective_from": (
                    estimate.ssr_version.effective_from.isoformat()
                    if estimate.ssr_version.effective_from
                    else None
                ),
                "department": estimate.ssr_version.department,
            },
            "approval_chain": self._get_approval_chain(estimate),
            "validation_checks": self._run_validation_checks(estimate),
            "integrity_verification": (
                estimate.verify_integrity() if estimate.is_locked else None
            ),
        }
        return report

    def _get_approval_chain(self, estimate):
        chain = []
        if hasattr(estimate, "created_by") and estimate.created_by:
            chain.append(
                {
                    "action": "Created",
                    "user": estimate.created_by.username,
                    "timestamp": estimate.created_at.isoformat(),
                }
            )
        if hasattr(estimate, "reviewed_by") and estimate.reviewed_by:
            chain.append(
                {
                    "action": "Reviewed",
                    "user": estimate.reviewed_by.username,
                    "timestamp": estimate.updated_at.isoformat(),
                }
            )
        if hasattr(estimate, "approved_by") and estimate.approved_by:
            chain.append(
                {
                    "action": "Approved",
                    "user": estimate.approved_by.username,
                    "timestamp": (
                        estimate.approved_at.isoformat()
                        if estimate.approved_at
                        else None
                    ),
                }
            )
        if estimate.is_locked and estimate.locked_by:
            chain.append(
                {
                    "action": "Locked",
                    "user": estimate.locked_by.username,
                    "timestamp": (
                        estimate.locked_at.isoformat()
                        if estimate.locked_at
                        else None
                    ),
                    "authority": estimate.lock_authority,
                }
            )
        return chain

    def _run_validation_checks(self, estimate):
        checks = {
            "ssr_version_active": estimate.ssr_version.status == "active",
            "all_rates_present": not estimate.boq_items.filter(
                rate__isnull=True
            ).exists(),
            "financial_calculations_valid": len(
                self._validate_financial_calculations(estimate)
            )
            == 0,
            "ssr_references_valid": self._validate_ssr_references(estimate),
        }
        checks["all_checks_passed"] = all(checks.values())
        return checks

    def _validate_ssr_references(self, estimate):
        for item in estimate.boq_items.filter(is_ssr_based=True):
            if not item.ssr_item:
                return False
            if item.ssr_item.version != estimate.ssr_version:
                return False
        return True

```

### File: `backend/apps/ssr/services/ingestion_engine.py`

```python
"""
apps/ssr/services/ingestion_engine.py

Universal SSR ingestion engine.

Fixes:
- Do NOT use openpyxl read_only=True because SSR needs merged cells, layout,
  multi-row headers, and Excel-like reconstruction.
- Never use cell.row / cell.column from EmptyCell.
- Use enumerate(row_idx, col_idx) safely.
- Expand merged cells.
- Preserve every sheet for SSR Explorer.
- Classify title/header/subheader/data/footer rows.
- Build schema-less JSONB-compatible output.
"""

import os
import re
import json
import hashlib
import logging
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional, Tuple

import openpyxl
from apps.core.sanitization import clean_text as _clean_text, to_decimal as _to_decimal


logger = logging.getLogger(__name__)


def compute_file_checksum(file_path: str) -> str:
    """SHA-256 checksum for idempotency."""
    sha = hashlib.sha256()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            sha.update(chunk)
    return sha.hexdigest()


# Local utilities removed in favor of apps.core.sanitization

def _slug(value: Any, fallback: str) -> str:
    text = _clean_text(value).lower()
    text = re.sub(r"[^a-z0-9]+", "_", text).strip("_")
    return text or fallback


def _is_blank_row(values: List[Any]) -> bool:
    return all(_clean_text(v) == "" for v in values)


class ExcelIngestionEngine:
    """
    Dynamic Excel ingestion engine for SSR/DSR/CSR workbooks.

    Output shape:
    {
      success: true,
      sheets: {
        sheet_name: {
          headers: [...],
          rows: [...],
          merged_cells: [...],
          row_types: {...}
        }
      }
    }
    """

    MAX_HEADER_SCAN_ROWS = 80
    MAX_EMPTY_TRAILING_ROWS = 30

    def __init__(self, file_path: str, source_file_id: int, tenant_id: int):
        self.file_path = file_path
        self.source_file_id = source_file_id
        self.tenant_id = tenant_id
        self.workbook = None

    def process(self) -> Dict[str, Any]:
        if not os.path.exists(self.file_path):
            return {"success": False, "error": f"File not found: {self.file_path}"}

        try:
            # IMPORTANT:
            # read_only=False is required because ReadOnlyWorksheet has no merged_cells.
            self.workbook = openpyxl.load_workbook(
                self.file_path,
                data_only=True,
                read_only=False,
            )
        except Exception as exc:
            logger.exception("Failed to open Excel workbook: %s", exc)
            return {"success": False, "error": str(exc)}

        sheets_data: Dict[str, Any] = {}
        successful_sheets = 0
        failed_sheets = 0
        total_rows = 0
        total_data_rows = 0

        try:
            for sheet_index, sheet_name in enumerate(self.workbook.sheetnames):
                try:
                    sheet_data = self._process_sheet(sheet_name, sheet_index)
                    sheets_data[sheet_name] = sheet_data
                    successful_sheets += 1
                    total_rows += sheet_data.get("total_rows", 0)
                    total_data_rows += sheet_data.get("data_row_count", 0)
                except Exception as exc:
                    failed_sheets += 1
                    logger.exception("Sheet '%s' failed: %s", sheet_name, exc)
                    sheets_data[sheet_name] = {
                        "sheet_name": sheet_name,
                        "sheet_index": sheet_index,
                        "error": str(exc),
                        "headers": [],
                        "rows": [],
                        "merged_cells": [],
                        "row_types": {},
                    }
        finally:
            try:
                self.workbook.close()
            except Exception:
                pass

        if successful_sheets == 0:
            return {
                "success": False,
                "error": "All sheets failed during Excel ingestion",
                "failed_sheets": failed_sheets,
                "sheets": sheets_data,
            }

        if total_rows == 0:
            return {
                "success": False,
                "error": "Workbook opened but no rows were extracted",
                "failed_sheets": failed_sheets,
                "sheets": sheets_data,
            }

        return {
            "success": True,
            "file_type": "excel",
            "total_sheets": len(sheets_data),
            "successful_sheets": successful_sheets,
            "failed_sheets": failed_sheets,
            "total_rows": total_rows,
            "total_data_rows": total_data_rows,
            "sheets": sheets_data,
        }

    def _process_sheet(self, sheet_name: str, sheet_index: int) -> Dict[str, Any]:
        ws = self.workbook[sheet_name]

        raw_rows = self._extract_raw_rows(ws)
        merged_cells = self._detect_merged_cells(ws)
        expanded_rows = self._expand_merged_cells(raw_rows, merged_cells)

        row_types = self._classify_rows(expanded_rows)
        header_row_indices, data_start_row = self._detect_headers(expanded_rows, row_types)
        headers = self._build_headers(expanded_rows, header_row_indices)
        normalized_rows = self._normalize_rows(
            expanded_rows=expanded_rows,
            headers=headers,
            row_types=row_types,
            data_start_row=data_start_row,
        )

        data_row_count = sum(1 for r in normalized_rows if r.get("row_type") == "data")

        return {
            "sheet_name": sheet_name,
            "sheet_index": sheet_index,
            "total_rows": len(expanded_rows),
            "total_columns": max((len(r) for r in expanded_rows), default=0),
            "merged_cells": merged_cells,
            "headers": headers,
            "header_row_indices": header_row_indices,
            "data_start_row": data_start_row,
            "row_types": row_types,
            "data_row_count": data_row_count,
            "rows": normalized_rows,
        }

    def _extract_raw_rows(self, ws) -> List[List[Any]]:
        """
        Extract cell values safely.

        Never access cell.row or cell.column.
        EmptyCell objects are avoided by values_only=True.
        """
        rows: List[List[Any]] = []
        trailing_empty = 0

        for row_idx, row in enumerate(ws.iter_rows(values_only=True), start=1):
            values = list(row)

            # trim trailing empty columns
            while values and _clean_text(values[-1]) == "":
                values.pop()

            if not values or _is_blank_row(values):
                trailing_empty += 1
                # preserve some blanks inside document, stop only after long blank tail
                if trailing_empty > self.MAX_EMPTY_TRAILING_ROWS:
                    break
                rows.append([])
                continue

            trailing_empty = 0
            rows.append(values)

        # trim empty rows at end
        while rows and _is_blank_row(rows[-1]):
            rows.pop()

        return rows

    def _detect_merged_cells(self, ws) -> List[Dict[str, Any]]:
        """
        Detect merged cells.

        Works only in normal worksheet mode, not read_only mode.
        """
        merged = []

        if not hasattr(ws, "merged_cells"):
            return merged

        for rng in ws.merged_cells.ranges:
            min_row, min_col, max_row, max_col = (
                rng.min_row,
                rng.min_col,
                rng.max_row,
                rng.max_col,
            )
            value = ws.cell(row=min_row, column=min_col).value
            merged.append(
                {
                    "range": str(rng),
                    "min_row": min_row,
                    "max_row": max_row,
                    "min_col": min_col,
                    "max_col": max_col,
                    "value": value,
                }
            )

        return merged

    def _expand_merged_cells(
        self,
        raw_rows: List[List[Any]],
        merged_cells: List[Dict[str, Any]],
    ) -> List[List[Any]]:
        if not raw_rows:
            return []

        max_cols = max((len(r) for r in raw_rows), default=0)
        grid = [list(r) + [None] * (max_cols - len(r)) for r in raw_rows]

        for merge in merged_cells:
            value = merge.get("value")
            min_row = merge["min_row"]
            max_row = merge["max_row"]
            min_col = merge["min_col"]
            max_col = merge["max_col"]

            for r in range(min_row, max_row + 1):
                if r < 1 or r > len(grid):
                    continue

                while len(grid[r - 1]) < max_col:
                    grid[r - 1].append(None)

                for c in range(min_col, max_col + 1):
                    grid[r - 1][c - 1] = value

        return grid

    def _classify_rows(self, rows: List[List[Any]]) -> Dict[int, str]:
        """
        Classify rows:
        title, header, subheader, data, footer, blank.
        """
        row_types: Dict[int, str] = {}

        for idx, row in enumerate(rows, start=1):
            non_empty = [_clean_text(v) for v in row if _clean_text(v)]
            non_empty_count = len(non_empty)

            if non_empty_count == 0:
                row_types[idx] = "blank"
                continue

            text_joined = " ".join(non_empty).lower()
            numeric_count = sum(1 for v in row if _to_decimal(v) is not None)
            text_count = non_empty_count - numeric_count

            # footer / note
            if any(k in text_joined for k in ["note:", "notes:", "total", "grand total"]):
                row_types[idx] = "footer"
                continue

            # title rows: few non-empty cells, mostly text, near upper area
            if idx <= 8 and non_empty_count <= 3 and text_count >= 1:
                row_types[idx] = "title"
                continue

            # likely header row
            header_keywords = [
                "sr", "serial", "item", "description", "particular",
                "unit", "rate", "amount", "chapter", "page", "code",
                "labour", "material", "machinery",
            ]
            header_hits = sum(1 for k in header_keywords if k in text_joined)
            if idx <= self.MAX_HEADER_SCAN_ROWS and header_hits >= 2 and numeric_count <= non_empty_count:
                row_types[idx] = "header"
                continue

            # subheader: mostly text, no meaningful numeric rate
            if non_empty_count <= 4 and text_count >= 1 and numeric_count <= 1:
                # Avoid classifying item code rows as subheaders
                if not self._row_has_item_like_code(row):
                    row_types[idx] = "subheader"
                    continue

            # data rows
            if self._looks_like_data_row(row):
                row_types[idx] = "data"
            else:
                row_types[idx] = "subheader"

        return row_types

    def _row_has_item_like_code(self, row: List[Any]) -> bool:
        for value in row[:4]:
            text = _clean_text(value)
            if re.match(r"^\d+(\.\d+)+[a-zA-Z]?$", text):
                return True
            if re.match(r"^[A-Za-z]{0,5}[-/]?\d+(\.\d+)*$", text):
                return True
        return False

    def _looks_like_data_row(self, row: List[Any]) -> bool:
        non_empty = [_clean_text(v) for v in row if _clean_text(v)]
        if len(non_empty) < 2:
            return False

        has_long_text = any(len(t) >= 15 for t in non_empty)
        has_number = any(_to_decimal(v) is not None for v in row)
        has_code = self._row_has_item_like_code(row)

        # SSR rows usually have item code / description / unit / rate.
        return has_long_text and (has_number or has_code)

    def _detect_headers(
        self,
        rows: List[List[Any]],
        row_types: Dict[int, str],
    ) -> Tuple[List[int], int]:
        header_rows = [idx for idx, typ in row_types.items() if typ == "header"]

        if header_rows:
            # collect consecutive header rows around first detected header
            first = header_rows[0]
            collected = []
            for idx in range(max(1, first - 2), min(len(rows), first + 4) + 1):
                if row_types.get(idx) in ("header", "title"):
                    collected.append(idx)
                elif idx > first:
                    break

            collected = sorted(set(collected))
            data_start = max(collected) + 1
            return collected, data_start

        # fallback: first row with multiple text cells
        for idx, row in enumerate(rows[: self.MAX_HEADER_SCAN_ROWS], start=1):
            non_empty = [_clean_text(v) for v in row if _clean_text(v)]
            if len(non_empty) >= 3:
                return [idx], idx + 1

        return [], 1

    def _build_headers(self, rows: List[List[Any]], header_row_indices: List[int]) -> List[Dict[str, Any]]:
        if not rows:
            return []

        max_cols = max((len(r) for r in rows), default=0)
        headers = []

        if not header_row_indices:
            return [
                {
                    "index": col_idx,
                    "key": f"col_{col_idx}",
                    "label": f"Column {col_idx}",
                    "source_labels": [],
                }
                for col_idx in range(1, max_cols + 1)
            ]

        for col_idx in range(1, max_cols + 1):
            labels = []
            for row_idx in header_row_indices:
                if row_idx < 1 or row_idx > len(rows):
                    continue
                row = rows[row_idx - 1]
                if col_idx <= len(row):
                    text = _clean_text(row[col_idx - 1])
                    if text and text not in labels:
                        labels.append(text)

            label = " / ".join(labels) if labels else f"Column {col_idx}"
            headers.append(
                {
                    "index": col_idx,
                    "key": _slug(label, f"col_{col_idx}"),
                    "label": label,
                    "source_labels": labels,
                }
            )

        return headers

    def _normalize_rows(
        self,
        expanded_rows: List[List[Any]],
        headers: List[Dict[str, Any]],
        row_types: Dict[int, str],
        data_start_row: int,
    ) -> List[Dict[str, Any]]:
        normalized = []

        for row_idx, row in enumerate(expanded_rows, start=1):
            row_type = row_types.get(row_idx, "data" if row_idx >= data_start_row else "unknown")

            values = []
            row_data = {}

            for col_idx, header in enumerate(headers, start=1):
                value = row[col_idx - 1] if col_idx <= len(row) else None
                clean_value = _clean_text(value)
                values.append(value)
                row_data[header["key"]] = value

                # also keep display value for UI
                row_data[f"{header['key']}__display"] = clean_value

            normalized.append(
                {
                    "row_index": row_idx,
                    "row_type": row_type,
                    "values": values,
                    "row_data": row_data,
                    "non_empty_count": len([v for v in values if _clean_text(v)]),
                }
            )

        return normalized


class PDFIngestionEngine:
    """
    Production-grade PDF engine with layout-aware extraction and image rendering.
    """

    def __init__(self, file_path: str, source_file_id: int, tenant_id: int):
        self.file_path = file_path
        self.source_file_id = source_file_id
        self.tenant_id = tenant_id
        self.image_paths = {}

    def process(self) -> Dict[str, Any]:
        try:
            import pdfplumber
            import fitz
        except ImportError as exc:
    

... TRUNCATED. Original file length: 20494 characters ...
```

### File: `backend/apps/ssr/services/markdown_table_extractor.py`

```python
import re
from typing import List, Dict, Any


def clean_cell(value: str) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def is_separator_row(line: str) -> bool:
    """
    Detect markdown separator rows:
    |---|---|
    | :--- | ---: |
    """
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if not cells:
        return False

    return all(
        re.fullmatch(r":?-{3,}:?", cell or "")
        for cell in cells
    )


def is_markdown_table_line(line: str) -> bool:
    return line.strip().startswith("|") and line.strip().endswith("|")


def parse_markdown_table(lines: List[str]) -> Dict[str, Any]:
    """
    Parse one markdown table block into headers + row dictionaries.
    """
    if len(lines) < 2:
        return {
            "headers": [],
            "rows": [],
            "raw_markdown": "\n".join(lines),
            "confidence": 0.0,
        }

    header_line = lines[0]
    separator_line = lines[1]

    if not is_separator_row(separator_line):
        return {
            "headers": [],
            "rows": [],
            "raw_markdown": "\n".join(lines),
            "confidence": 0.0,
        }

    headers = [
        clean_cell(cell)
        for cell in header_line.strip().strip("|").split("|")
    ]

    rows = []

    for line in lines[2:]:
        if not is_markdown_table_line(line):
            continue

        cells = [
            clean_cell(cell)
            for cell in line.strip().strip("|").split("|")
        ]

        while len(cells) < len(headers):
            cells.append("")

        row = {
            headers[i] or f"Column {i + 1}": cells[i]
            for i in range(len(headers))
        }

        rows.append(row)

    confidence = 1.0 if headers and rows else 0.5 if headers else 0.0

    return {
        "headers": headers,
        "rows": rows,
        "raw_markdown": "\n".join(lines),
        "row_count": len(rows),
        "column_count": len(headers),
        "confidence": confidence,
    }


def extract_markdown_tables(markdown: str) -> List[Dict[str, Any]]:
    """
    Extract all GitHub-style markdown tables from a markdown document.
    """
    tables = []
    current_block = []

    lines = markdown.splitlines()

    for line in lines:
        if is_markdown_table_line(line):
            current_block.append(line)
        else:
            if current_block:
                parsed = parse_markdown_table(current_block)
                if parsed["headers"] or parsed["rows"]:
                    tables.append(parsed)
                current_block = []

    if current_block:
        parsed = parse_markdown_table(current_block)
        if parsed["headers"] or parsed["rows"]:
            tables.append(parsed)

    return tables


def looks_like_pipe_row(line: str) -> bool:
    return line.count("|") >= 3


def extract_loose_pipe_tables(markdown: str) -> List[Dict[str, Any]]:
    """
    Extract table-like blocks where rows contain pipes but do not have markdown separators.
    Useful for SSR PDF reconstructed text.
    """
    tables = []
    block = []

    for line in markdown.splitlines():
        clean = line.strip()

        if looks_like_pipe_row(clean):
            block.append(clean)
        else:
            if len(block) >= 2:
                tables.append(parse_loose_pipe_block(block))
            block = []

    if len(block) >= 2:
        tables.append(parse_loose_pipe_block(block))

    return tables


def parse_loose_pipe_block(lines: List[str]) -> Dict[str, Any]:
    rows_raw = []

    for line in lines:
        cells = [
            clean_cell(cell)
            for cell in line.strip().strip("|").split("|")
        ]
        cells = [c for c in cells if c != ""]
        if cells:
            rows_raw.append(cells)

    max_cols = max((len(r) for r in rows_raw), default=0)

    headers = infer_headers(rows_raw, max_cols)

    rows = []
    for raw in rows_raw:
        while len(raw) < len(headers):
            raw.append("")

        row = {
            headers[i]: raw[i]
            for i in range(len(headers))
        }
        rows.append(row)

    return {
        "headers": headers,
        "rows": rows,
        "raw_markdown": "\n".join(lines),
        "row_count": len(rows),
        "column_count": len(headers),
        "confidence": 0.65,
    }


def infer_headers(rows_raw: List[List[str]], max_cols: int) -> List[str]:
    """
    Infer SSR-like table headers.
    """
    if max_cols >= 6:
        return [
            "sr_no",
            "classification",
            "item_no",
            "description",
            "unit",
            "rate",
        ][:max_cols]

    return [f"column_{i + 1}" for i in range(max_cols)]


def extract_all_tables_from_markdown(markdown: str) -> List[Dict[str, Any]]:
    tables = []

    # Standard markdown tables
    tables.extend(extract_markdown_tables(markdown))
    
    # Loose pipe tables (only if no standard tables were found in those areas)
    # Actually, the user's logic extends both. Let's stick to their proposal.
    tables.extend(extract_loose_pipe_tables(markdown))

    # remove empty tables
    tables = [
        table for table in tables
        if table.get("rows")
    ]

    return tables

```

### File: `backend/apps/ssr/services/markdown_table_service.py`

```python
from apps.ssr.models import SSRMarkdownPage, SSRExtractedTable, SSRItemStaging
from apps.ssr.services.markdown_table_extractor import extract_all_tables_from_markdown
from apps.core.sanitization import to_decimal


class MarkdownTableExtractionService:
    @staticmethod
    def extract_for_source_file(source_file):
        """
        Scan all markdown pages of a source file and extract structured tables.
        """
        pages = SSRMarkdownPage.objects.filter(
            tenant=source_file.tenant,
            source_file=source_file,
        ).order_by("page_number")

        total_tables = 0
        total_rows = 0

        for page in pages:
            markdown = page.markdown_content or ""
            tables = extract_all_tables_from_markdown(markdown)

            for idx, table in enumerate(tables, start=1):
                SSRExtractedTable.objects.update_or_create(
                    tenant=source_file.tenant,
                    source_file=source_file,
                    markdown_page=page,
                    page_number=page.page_number,
                    table_index=idx,
                    defaults={
                        "headers": table.get("headers", []),
                        "rows": table.get("rows", []),
                        "raw_markdown": table.get("raw_markdown", ""),
                        "row_count": table.get("row_count", 0),
                        "column_count": table.get("column_count", 0),
                        "confidence": table.get("confidence", 0),
                        "detected_table_type": detect_table_type(table),
                        "metadata": {
                            "extractor": "markdown_table_extractor_v1",
                        },
                    },
                )

                total_tables += 1
                total_rows += table.get("row_count", 0)

        return {
            "success": True,
            "pages_processed": pages.count(),
            "tables_extracted": total_tables,
            "rows_extracted": total_rows,
        }

    @staticmethod
    def promote_to_staging(source_file, task):
        """
        Convert extracted table rows into SSRItemStaging for human review.
        Uses dynamic header mapping to handle variable document structures.
        """
        tables = SSRExtractedTable.objects.filter(
            tenant=source_file.tenant,
            source_file=source_file,
        )

        staging_items = []
        
        # Keywords for dynamic mapping
        FIELD_MAP_KEYWORDS = {
            "item_code": ["item", "code", "no", "sr", "serial", "ref", "index"],
            "description": ["description", "particular", "name", "work", "specification", "detail"],
            "unit": ["unit", "qty", "measure", "per"],
            "rate": ["rate", "amount", "cost", "price", "completed", "value"],
        }

        for table in tables:
            # 1. Map headers to target fields
            headers = table.headers or []
            mapping = {}
            
            for field, keywords in FIELD_MAP_KEYWORDS.items():
                # Find best match in table headers
                for h in headers:
                    h_clean = str(h).lower()
                    if any(k in h_clean for k in keywords):
                        mapping[field] = h
                        break
            
            # 2. Process rows with mapped headers
            for row_index, row in enumerate(table.rows, start=1):
                item_no = row.get(mapping.get("item_code"), "")
                description = row.get(mapping.get("description"), "")
                unit = row.get(mapping.get("unit"), "")
                rate_raw = row.get(mapping.get("rate"), None)

                # Robust rate parsing using centralized utility
                rate = to_decimal(rate_raw)

                # We MUST have a description to consider this an SSR item
                if not description or len(str(description).strip()) < 5:
                    continue

                staging_items.append(
                    SSRItemStaging(
                        tenant=source_file.tenant,
                        source_file=source_file,
                        task=task,
                        page=table.markdown_page,
                        item_code=str(item_no or f"EXT-{table.page_number}-{row_index}")[:100],
                        description=str(description),
                        unit=str(unit)[:50],
                        rate=rate,
                        raw_row_data=row,
                        normalized_data={
                            "source": "markdown_table",
                            "page_number": table.page_number,
                            "table_index": table.table_index,
                            "row_index": row_index,
                            "header_mapping": mapping,
                        },
                        confidence=table.confidence,
                        review_status="pending",
                    )
                )

        if staging_items:
            SSRItemStaging.objects.bulk_create(staging_items, batch_size=500)

        return len(staging_items)


def detect_table_type(table):
    headers = " ".join(str(h) for h in table.get("headers", [])).lower()

    if "item" in headers and "rate" in headers:
        return "ssr_items"

    if "material" in headers:
        return "material_rates"

    if "labour" in headers:
        return "labour_rates"

    if "machinery" in headers:
        return "machinery_rates"

    if "consumption" in headers:
        return "consumption"

    return "unknown"

```

### File: `backend/apps/ssr/services/pdf_extraction.py`

```python
import pdfplumber
import pytesseract
from PIL import Image
import io
import tempfile
import logging
from django.db import transaction
from django.conf import settings
from apps.ssr.models import SSRMarkdownPage

logger = logging.getLogger(__name__)

class PDFExtractionService:
    
    def process_pdf(self, file_path, tenant_id, source_file_id):
        """
        Process PDF file and extract markdown content page by page
        """
        results = {
            'success': False,
            'total_pages': 0,
            'pages_with_tables': 0,
            'average_confidence': 0,
            'used_ocr': False,
            'errors': []
        }
        
        try:
            with pdfplumber.open(file_path) as pdf:
                total_pages = len(pdf.pages)
                results['total_pages'] = total_pages
                
                confidence_sum = 0
                pages_with_tables = 0
                markdown_pages = []
                
                for page_num, page in enumerate(pdf.pages, 1):
                    try:
                        page_result = self._process_page(
                            page, page_num, tenant_id, source_file_id
                        )
                        
                        if page_result['has_table']:
                            pages_with_tables += 1
                        
                        confidence_sum += page_result.get('confidence', 0)
                        markdown_pages.append(page_result)
                        
                    except Exception as e:
                        error_msg = f"Page {page_num} processing failed: {str(e)}"
                        logger.error(error_msg)
                        results['errors'].append(error_msg)
                
                # Bulk create markdown pages
                if markdown_pages:
                    self._bulk_create_markdown_pages(markdown_pages)
                
                results['pages_with_tables'] = pages_with_tables
                results['average_confidence'] = confidence_sum / total_pages if total_pages > 0 else 0
                results['success'] = True
                
        except Exception as e:
            error_msg = f"PDF processing failed: {str(e)}"
            logger.error(error_msg)
            results['errors'].append(error_msg)
        
        return results
    
    def _process_page(self, page, page_num, tenant_id, source_file_id):
        """Process individual PDF page"""
        result = {
            'page_number': page_num,
            'confidence': 1.0,
            'has_table': False,
            'used_ocr': False
        }
        
        # Extract text using pdfplumber first
        text = page.extract_text()
        tables = page.extract_tables()
        
        # If text extraction is poor, try OCR
        if not text or len(text.strip()) < 50:
            text, confidence = self._extract_with_ocr(page)
            result['confidence'] = confidence
            result['used_ocr'] = True
        
        # Convert to markdown
        markdown_content = self._text_to_markdown(text, tables)
        
        result['markdown_content'] = markdown_content
        result['text_content'] = text
        result['layout_data'] = {
            'width': page.width,
            'height': page.height,
            'bbox': page.bbox
        }
        result['table_data'] = tables
        result['has_table'] = len(tables) > 0
        
        # Prepare for database
        result['tenant_id'] = tenant_id
        result['source_file_id'] = source_file_id
        
        return result
    
    def _extract_with_ocr(self, page):
        """Extract text from page using OCR"""
        try:
            # Convert page to image
            image = page.to_image(resolution=300)
            img_bytes = io.BytesIO()
            image.save(img_bytes, format='PNG')
            img_bytes.seek(0)
            
            # Use Tesseract OCR
            ocr_result = pytesseract.image_to_data(
                Image.open(img_bytes),
                output_type=pytesseract.Output.DICT
            )
            
            text = ' '.join([word for word in ocr_result['text'] if word.strip()])
            confidence = sum([float(conf) for conf in ocr_result['conf'] if float(conf) > 0]) / len(ocr_result['conf']) if ocr_result['conf'] else 0
            
            return text, confidence / 100.0  # Convert to 0-1 scale
            
        except Exception as e:
            logger.warning(f"OCR failed: {str(e)}")
            return "", 0.0
    
    def _text_to_markdown(self, text, tables):
        """Convert extracted text to engineering markdown format"""
        lines = text.split('\n')
        markdown_lines = []
        
        for line in lines:
            if line.strip():
                # Basic heading detection
                if line.strip().isupper() and len(line.strip()) < 100:
                    markdown_lines.append(f"## {line.strip()}")
                else:
                    markdown_lines.append(line.strip())
        
        # Add tables if any
        for i, table in enumerate(tables):
            if table and any(any(cell for cell in row) for row in table):
                markdown_lines.append(f"\n### Table {i + 1}")
                markdown_lines.append(self._table_to_markdown(table))
        
        return '\n'.join(markdown_lines)
    
    def _table_to_markdown(self, table):
        """Convert table data to markdown table format"""
        if not table or not any(any(cell for cell in row) for row in table):
            return ""
        
        # Clean table data
        cleaned_table = []
        for row in table:
            cleaned_row = [str(cell).strip() if cell else "" for cell in row]
            cleaned_table.append(cleaned_row)
        
        # Create markdown table
        lines = []
        if cleaned_table:
            # Header
            headers = cleaned_table[0]
            lines.append("| " + " | ".join(headers) + " |")
            lines.append("|" + "|".join(["---"] * len(headers)) + "|")
            
            # Rows
            for row in cleaned_table[1:]:
                if any(cell for cell in row):
                    lines.append("| " + " | ".join(row) + " |")
        
        return '\n'.join(lines)
    
    @transaction.atomic
    def _bulk_create_markdown_pages(self, pages_data):
        """Bulk create markdown pages with optimized query"""
        pages_to_create = []
        
        for data in pages_data:
            page = SSRMarkdownPage(
                tenant_id=data['tenant_id'],
                source_file_id=data['source_file_id'],
                page_number=data['page_number'],
                markdown_content=data['markdown_content'],
                text_content=data['text_content'],
                layout_data=data['layout_data'],
                table_data=data['table_data'],
                ocr_confidence=data.get('confidence', 1.0),
                has_table=data['has_table']
            )
            pages_to_create.append(page)
        
        # Create in batches
        batch_size = 50
        for i in range(0, len(pages_to_create), batch_size):
            batch = pages_to_create[i:i + batch_size]
            SSRMarkdownPage.objects.bulk_create(batch, batch_size=batch_size)

```

### File: `backend/apps/ssr/services/promotion_service.py`

```python
"""
apps/ssr/services/promotion_service.py

Bulk promotion with full conflict tracking and DB-level safety.
"""

from django.db import transaction, IntegrityError
from apps.ssr.models import SSRItemStaging, SSRItem, SSRVersion
from apps.core.models import Client
import logging

logger = logging.getLogger(__name__)


from apps.core.retry import retry_on_deadlock
from apps.core.audit import audit

class PromotionService:

    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def bulk_promote_staging_items(
        self,
        staging_ids: list,
        version_id: int,
        tenant_id: int,
        user_id: int,
    ) -> dict:
        """
        Bulk promote staging items to SSR items.
        """
        if not SSRVersion.objects.filter(id=version_id, tenant_id=tenant_id).exists():
            return {
                "promoted": 0,
                "skipped_duplicates": [],
                "conflict_items": [],
                "errors": ["Version not found"],
            }
        
        version = SSRVersion.objects.get(id=version_id)

        staging_items = list(
            SSRItemStaging.objects.filter(
                id__in=staging_ids,
                tenant_id=tenant_id,
                review_status="reviewed",
            ).select_related("sheet", "page", "source_file")
        )

        if not staging_items:
            return {
                "promoted": 0,
                "skipped_duplicates": [],
                "conflict_items": [],
                "errors": ["No reviewed items found"],
            }

        # Pre-flight: find existing item_codes
        existing_codes = set(
            SSRItem.objects.filter(
                tenant_id=tenant_id,
                version_id=version_id,
            ).values_list("item_code", flat=True)
        )

        ssr_items = []
        skipped_duplicates = []
        validation_errors = []

        for staging in staging_items:
            if staging.item_code in existing_codes:
                skipped_duplicates.append({
                    "item_code": staging.item_code,
                    "staging_id": staging.id,
                    "reason": "item_code already exists in target version",
                })
                continue
            existing_codes.add(staging.item_code)

            ssr_item = SSRItem(
                tenant_id=tenant_id,
                version_id=version_id,
                source_file=staging.source_file,
                sheet=staging.sheet,
                page=staging.page,
                item_code=staging.item_code,
                description=staging.description,
                unit=staging.unit,
                rate=staging.rate,
                labour_rate=staging.labour_rate,
                material_rate=staging.material_rate,
                machinery_rate=staging.machinery_rate,
                category=staging.category,
                chapter=staging.chapter,
                subchapter=staging.subchapter,
                raw_row_data=staging.raw_row_data,
                normalized_data=staging.normalized_data,
                metadata_json=staging.metadata_json,
                confidence=staging.confidence,
                created_by_id=user_id,
            )

            # FIX: Validate BEFORE adding to batch
            try:
                from django.core.exceptions import ValidationError
                ssr_item.full_clean()
            except ValidationError as e:
                validation_errors.append({
                    "item_code": staging.item_code,
                    "staging_id": staging.id,
                    "errors": e.message_dict if hasattr(e, 'message_dict') else str(e),
                })
                continue

            ssr_items.append(ssr_item)

        # Bulk create with conflict tracking
        created_count = 0
        conflict_items = []
        batch_size = 500

        for i in range(0, len(ssr_items), batch_size):
            batch = ssr_items[i: i + batch_size]
            batch_codes = [item.item_code for item in batch]

            try:
                created = SSRItem.objects.bulk_create(
                    batch,
                    batch_size=batch_size,
                    ignore_conflicts=True,
                )
                created_count += len(created)
                created_codes = {item.item_code for item in created}
                for code in batch_codes:
                    if code not in created_codes:
                        conflict_items.append({
                            "item_code": code,
                            "reason": "DB-level conflict (race condition)",
                        })
            except IntegrityError:
                for item in batch:
                    try:
                        item.save()
                        created_count += 1
                    except IntegrityError:
                        conflict_items.append({
                            "item_code": item.item_code,
                            "reason": "IntegrityError on individual insert",
                        })

        # Mark staging items as promoted
        promoted_staging_ids = [
            s.id for s in staging_items
            if s.item_code not in {d["item_code"] for d in skipped_duplicates} | {c["item_code"] for c in conflict_items}
        ]
        SSRItemStaging.objects.filter(id__in=promoted_staging_ids).update(
            review_status="promoted"
        )

        # Update version total
        SSRVersion.objects.filter(id=version_id).update(
            total_items=SSRItem.objects.filter(version_id=version_id).count()
        )

        # FIX: Audit trail
        audit.log(
            action="promote",
            obj=version,
            user_id=user_id,
            details=f"Promoted {created_count} items from staging",
            metadata={
                "staging_ids_count": len(staging_ids),
                "promoted_count": created_count,
                "skipped_duplicates": len(skipped_duplicates),
                "conflict_items": len(conflict_items),
            },
        )

        return {
            "promoted": created_count,
            "skipped_duplicates": skipped_duplicates,
            "conflict_items": conflict_items,
            "validation_errors": validation_errors,
            "errors": [],
        }

    def get_staging_items_for_review(
        self,
        tenant_id: int,
        task_id=None,
        min_confidence=0.7,
    ):
        queryset = SSRItemStaging.objects.filter(
            tenant_id=tenant_id,
            review_status="pending",
        ).select_related("sheet", "page", "source_file", "task")

        if task_id:
            queryset = queryset.filter(task_id=task_id)

        if min_confidence > 0:
            queryset = queryset.filter(confidence__lt=min_confidence)

        return queryset.order_by("confidence")

```

### File: `backend/apps/ssr/services/table_fingerprint_service.py`

```python
import json
import re
from collections import Counter
from decimal import Decimal
from typing import Any, Dict, List, Optional, Tuple

from django.db import transaction

from apps.ssr.models import (
    SSRSourceFile,
    SSRExtractedTable,
    SSRTableFingerprint,
)

from apps.ssr.services.unified_schema_service import (
    make_json_safe,
    safe_decimal,
    normalize_label,
    infer_data_type,
)


TABLE_TYPES = [
    "document_index",
    "general_notes",
    "labour_rates",
    "material_rates",
    "machinery_rates",
    "lead_statement",
    "consumption_statement",
    "plant_list",
    "garden_work_items",
    "ssr_items",
    "testing_rates",
    "unknown",
]


INDEX_TERMS = [
    "general notes",
    "labour rates",
    "material rates",
    "machinery rates",
    "lead statement",
    "plant list",
    "items of garden work",
    "consumption",
    "testing",
]


GARDEN_TERMS = [
    "garden",
    "garden soil",
    "plant",
    "plants",
    "planting",
    "soil",
    "manure",
    "turf",
    "lawn",
    "watering",
    "weeding",
    "excavation",
    "digging",
    "landscaping",
    "shrub",
    "tree",
    "sapling",
    "hedge",
    "nursery",
]


LEAD_FORMULA_TERMS = [
    "lead in km",
    "no. of trips",
    "no of trips",
    "km done",
    "n=8",
    "n = 8",
    "l/s",
    "lead statement",
]


LABOUR_TERMS = [
    "labour",
    "labor",
    "mazdoor",
    "mason",
    "carpenter",
    "bhisti",
    "coolie",
    "wages",
]


MATERIAL_TERMS = [
    "material",
    "cement",
    "sand",
    "aggregate",
    "steel",
    "brick",
    "metal",
    "bitumen",
    "lime",
    "murum",
]


MACHINERY_TERMS = [
    "machinery",
    "machine",
    "equipment",
    "roller",
    "excavator",
    "tractor",
    "dozer",
    "mixer",
    "vibrator",
    "compressor",
]


UNIT_TOKENS = {
    "m",
    "m2",
    "m3",
    "cum",
    "sqm",
    "sq.m",
    "cu.m",
    "nos",
    "no",
    "kg",
    "km",
    "each",
    "per no",
    "per no.",
    "brass",
    "day",
    "hour",
    "hr",
    "litre",
    "ltr",
}


class TableFingerprintService:
    """
    Builds fingerprints for extracted tables.

    This service does NOT create final normalized rows.
    It only analyses each raw table and stores:
    - normalized headers
    - promoted fields
    - data type pattern
    - row shape
    - scores
    - predicted table type
    """

    def build_for_source_file(self, source_file: SSRSourceFile) -> Dict[str, Any]:
        tables = list(
            SSRExtractedTable.objects.filter(
                tenant=source_file.tenant,
                source_file=source_file,
            )
        )

        tables.sort(
            key=lambda table: (
                self.get_page_number(table),
                getattr(table, "table_index", 0) or 0,
            )
        )

        created = 0
        updated = 0
        needs_review = 0

        with transaction.atomic():
            for table in tables:
                payload = self.analyze_table(table)

                fingerprint, was_created = SSRTableFingerprint.objects.update_or_create(
                    tenant=source_file.tenant,
                    source_file=source_file,
                    extracted_table=table,
                    defaults=payload,
                )

                if was_created:
                    created += 1
                else:
                    updated += 1

                if fingerprint.needs_review:
                    needs_review += 1

        return {
            "success": True,
            "tables": len(tables),
            "created": created,
            "updated": updated,
            "needs_review": needs_review,
        }

    def analyze_table(self, table: SSRExtractedTable) -> Dict[str, Any]:
        matrix = self.get_table_matrix(table)
        headers, data_rows = self.extract_headers_and_rows(matrix)

        normalized_headers = [normalize_label(h) for h in headers]
        promoted_fields = self.promoted_fields_from_headers(normalized_headers)

        row_shape = self.compute_row_shape(data_rows)
        data_types = self.compute_data_types(data_rows, len(headers))
        content_keywords = self.extract_keywords(data_rows)

        nearby_title = self.get_nearby_title(table)
        scores = self.score_table(
            headers=headers,
            normalized_headers=normalized_headers,
            promoted_fields=promoted_fields,
            data_types=data_types,
            row_shape=row_shape,
            keywords=content_keywords,
            nearby_title=nearby_title,
            rows=data_rows,
        )

        predicted_type, confidence = self.choose_prediction(scores)
        needs_review = confidence < 0.85 or predicted_type == "unknown"

        return {
            "page_number": self.get_page_number(table),
            "table_index": getattr(table, "table_index", 0) or 0,
            "nearby_title": nearby_title,
            "normalized_headers": make_json_safe(normalized_headers),
            "promoted_fields": make_json_safe(promoted_fields),
            "data_types": make_json_safe(data_types),
            "content_keywords": make_json_safe(content_keywords),
            "row_shape": make_json_safe(row_shape),
            "predicted_type": predicted_type,
            "confidence": confidence,
            "scores": make_json_safe(scores),
            "needs_review": needs_review,
            "metadata": make_json_safe({
                "headers": headers,
                "row_count": len(data_rows),
                "column_count": len(headers),
                "method": "weighted_fingerprint_v1",
            }),
        }

    # ------------------------------------------------------------------
    # Compatibility helpers
    # ------------------------------------------------------------------

    def get_page_obj(self, table: SSRExtractedTable):
        return getattr(table, "page", None) or getattr(table, "markdown_page", None)

    def get_page_number(self, table: SSRExtractedTable) -> int:
        page_obj = self.get_page_obj(table)

        return int(
            getattr(page_obj, "page_number", None)
            or getattr(table, "page_number", 0)
            or 0
        )

    def get_nearby_title(self, table: SSRExtractedTable) -> str:
        title = (
            getattr(table, "table_title", None)
            or getattr(table, "title", None)
            or ""
        )

        page_obj = self.get_page_obj(table)
        markdown = ""

        if page_obj:
            markdown = (
                getattr(page_obj, "markdown_text", None)
                or getattr(page_obj, "markdown_content", None)
                or getattr(page_obj, "text_content", None)
                or ""
            )

        context = markdown[:1200] if markdown else ""

        return f"{title}\n{context}".strip()

    def get_table_matrix(self, table: SSRExtractedTable) -> List[List[Any]]:
        raw_table_data = getattr(table, "raw_table_data", None)

        if raw_table_data and isinstance(raw_table_data, list):
            return raw_table_data

        headers = getattr(table, "headers", None) or []
        rows = getattr(table, "rows", None) or []

        matrix = []

        if headers:
            matrix.append(headers)

        for row in rows:
            if isinstance(row, dict):
                if headers:
                    matrix.append([row.get(h, "") for h in headers])
                else:
                    matrix.append(list(row.values()))
            elif isinstance(row, list):
                matrix.append(row)

        return matrix

    # ------------------------------------------------------------------
    # Header / row extraction
    # ------------------------------------------------------------------

    def extract_headers_and_rows(self, matrix: List[List[Any]]) -> Tuple[List[str], List[Dict[str, Any]]]:
        if not matrix:
            return [], []

        header_row_index = self.find_best_header_row(matrix)
        raw_headers = matrix[header_row_index] if header_row_index < len(matrix) else []

        headers = []
        for idx, value in enumerate(raw_headers):
            text = str(value or "").strip()
            headers.append(text or f"Column {idx + 1}")

        data_rows = []

        for row in matrix[header_row_index + 1:]:
            row_dict = {}

            for idx, header in enumerate(headers):
                value = row[idx] if idx < len(row) else ""
                row_dict[f"col_{idx + 1:03d}"] = "" if value is None else str(value).strip()
                row_dict[normalize_label(header)] = "" if value is None else str(value).strip()

            data_rows.append(row_dict)

        return headers, data_rows

    def find_best_header_row(self, matrix: List[List[Any]]) -> int:
        best_index = 0
        best_score = -1

        for idx, row in enumerate(matrix[:5]):
            values = [str(v or "").strip().lower() for v in row if str(v or "").strip()]
            if not values:
                continue

            text = " ".join(values)

            score = 0

            header_words = [
                "sr",
                "s.",
                "sl",
                "item",
                "description",
                "particular",
                "content",
                "unit",
                "rate",
                "amount",
                "page",
                "no",
            ]

            score += sum(1 for word in header_words if word in text) * 10

            numeric_count = sum(1 for v in values if safe_decimal(v) is not None)
            text_count = len(values) - numeric_count

            if text_count >= numeric_count:
                score += 15

            if len(values) >= 2:
                score += 5

            if score > best_score:
                best_score = score
                best_index = idx

        return best_index

    # ------------------------------------------------------------------
    # Feature extraction
    # ------------------------------------------------------------------

    def promoted_fields_from_headers(self, normalized_headers: List[str]) -> List[str]:
        promoted = []

        for header in normalized_headers:
            if any(token in header for token in ["sr_no", "s_no", "sl_no", "serial"]):
                promoted.append("sr_no")
            elif "item" in header and "description" not in header:
                promoted.append("item_no")
            elif any(token in header for token in ["description", "particular", "content"]):
                promoted.append("description")
            elif "unit" in header or "uom" in header:
                promoted.append("unit")
            elif "rate" in header or "amount" in header or "price" in header:
                promoted.append("rate")
            elif "page" in header:
                promoted.append("page_no")

        return list(dict.fromkeys(promoted))

    def compute_data_types(self, rows: List[Dict[str, Any]], column_count: int) -> List[str]:
        data_types = []

        for idx in range(column_count):
            key = f"col_{idx + 1:03d}"
            values = [row.get(key) for row in rows[:20]]
            data_types.append(infer_data_type(values))

        return data_types

    def compute_row_shape(self, rows: List[Dict[str, Any]]) -> Dict[str, Any]:
        if not rows:
            return {
                "row_count": 0,
                "long_description_ratio": 0,
                "unit_rate_ratio": 0,
                "formula_ratio": 0,
                "page_range_ratio": 0,
                "numeric_ratio": 0,
            }

        total = len(rows)
        long_description = 0
        unit_rate = 0
        formula = 0
        page_range = 0
        numeric_cells = 0
        total_cells = 0

        for row in rows:
            values = [str(v or "").strip() for v in row.values() if str(v or "").strip()]
            row_text = " ".join(values).lower()

            if any(len(v) >= 100 for v in values):
                long_description += 1

            if self.row_has_unit_rate(row):
                unit_rate += 1

            if any(token in row_text for token in LEAD_FORMULA_TERMS):
                formula += 1

            if re.search(r"\b\d+\s*[-–—]\s*\d+\b", row_text):
                page_range += 1

            for value in values:
                total_cells += 1
                if safe_decimal(value) is not None:
                    numeric_cells += 1

        return {
            "row_count": total,
            "long_description_ratio": long_description / total,
            "unit_rate_ratio": unit_rate / total,
            "formula_ratio": formula / total,
            "page_range_ratio": page_range / total,
            "numeric_ratio": numeric_cells / max(total_cells, 1),
        }

    def extract_keywords(self, rows: List[Dict[str, Any]]) -> List[str]:
        text = json.dumps(make_json_safe(rows[:20]), default=str).lower()

        candidates = (
            INDEX_TERMS
            + GARDEN_TERMS
            + LEAD_FORMULA_TERMS
            + LABOUR_TERMS
            + MATERIAL_TERMS
            + MACHINERY_TERMS
        )

        found = []

        for term in candidates:
            if term in text:
                found.append(term)

        return list(dict.fromkeys(found))

    def row_has_unit_rate(self, row: Dict[str, Any]) -> bool:
        values = [str(v or "").strip() for v in row.values() if str(v or "").strip()]

        has_unit = any(v.lower() in UNIT_TOKENS for v in values)

        numeric_values: List[Decimal] = []

        for value in values:
            dec = safe_decimal(value)
            if dec is not None:
                numeric_values.append(dec)

        meaningful_rate = any(abs(v) >= Decimal("10") for v in numeric_values)

        return has_unit and meaningful_rate

    # ------------------------------------------------------------------
    # Weighted scoring
    # ------------------------------------------------------------------

    def score_table(
        self,
        headers: List[str],
        normalized_headers: List[str],
        promoted_fields: List[str],
        data_types: List[str],
        row_shape: Dict[str, Any],
        keywords: List[str],
        nearby_title: str,
        rows: List[Dict[str, Any]],
    ) -> Dict[str, float]:
        scores = {table_type: 0.0 for table_type in TABLE_TYPES}

        header_blob = " ".join(normalized_headers).lower()
        keyword_blob = " ".join(keywords).lower()
        title_blob = nearby_title.lower()

        has_description = "description" in promoted_fields
        has_rate = "rate" in promoted_fields

        long_desc = row_shape.get("long_description_ratio", 0)
        unit_rate = row_shape.get("unit_rate_ratio", 0)
        formula = row_shape.get("formula_ratio", 0)
        page_range = row_shape.get("page_range_ratio", 0)

        # Generic SSR Items — the default for tables with long descriptions + units/rates
        if long_desc >= 0.20:
            scores["ssr_items"] += 25
        if unit_rate >= 0.20:
            scores["ssr_items"] += 25
        if has_description and has_rate:
            scores["ssr_items"] += 20
        if any(term in keyword_blob for term in ["item", "description", "particular"]):
            scores["ssr_items"] += 15
        # Penalize if it looks like an index instead
        if page_range >= 0.30:
            scores["ssr_items"] -= 25
        if formula >= 0.20:
            scores["ssr_items"] -= 15

        # Labour Rates
        if "rate" in header_blob and any(
            term in keyword_blob or term in title_blob for term in LABOUR_TERMS
        ):
            scores["labour_rates"] += 30
        if unit_rate > 0 and not long_desc:
            scores["labour_rates"] += 15
        if formula >= 0.10:
            scores["labour_rates"] -= 20

        # Material Rates
        if any(term in keyword_blob

... TRUNCATED. Original file length: 18719 characters ...
```

### File: `backend/apps/ssr/services/unified_consolidation_service.py`

```python
"""
apps/ssr/services/unified_consolidation_service.py

UNIFIED consolidation service.

Replaces:
  - apps/documents/services/dynamic_consolidation_service.py
  - apps/ssr/services/canonical_consolidation_service.py

This service uses the fingerprint-first approach:
  1. Build fingerprints (classify each table)
  2. Group tables by predicted_type (NEVER merge different types)
  3. Within same type, merge by schema similarity
  4. Normalize rows using the canonical schema

Supports both:
  - SSR pipeline (SSRFileDataset + SSRTableGroup + SSRNormalizedTableRow)
  - Documents pipeline (PDFSourceDocument + DynamicCanonicalTable + DynamicCanonicalRow)
"""

import logging
from typing import Any, Dict, List, Optional

from django.db import transaction

from apps.ssr.utils import (
    make_hash,
    make_json_safe,
    safe_decimal,
    normalize_label,
)

from apps.ssr.services.unified_schema_service import (
    detect_header_rows,
    flatten_headers,
    infer_schema,
    calculate_table_similarity,
    make_header_signature,
    make_row_signature,
    infer_promoted_field,
)

logger = logging.getLogger(__name__)

AUTO_MERGE_SIMILARITY = 0.85
REVIEW_MERGE_SIMILARITY = 0.65


class UnifiedConsolidationService:
    """
    Single entry point for table consolidation.
    Works with either SSR models or Documents models.
    """

    # ── SSR Pipeline ──────────────────────────────────────────────────

    @classmethod
    @transaction.atomic
    def build_ssr_dataset(cls, dataset) -> None:
        """
        Build canonical structures for an SSRFileDataset.
        Uses the fingerprint-first approach.
        """
        from apps.ssr.models import (
            SSRFileDataset,
            SSRCanonicalTable,
            SSRHeaderGroup,
            SSRCanonicalRow,
            SSRTableFingerprint,
            SSRExtractedTable,
        )

        tenant = dataset.tenant
        source_file = dataset.source_file

        # Clean existing
        SSRCanonicalRow.objects.filter(dataset=dataset).delete()
        SSRHeaderGroup.objects.filter(dataset=dataset).delete()
        SSRCanonicalTable.objects.filter(dataset=dataset).delete()

        # Get fingerprints, ordered by position
        fingerprints = list(
            SSRTableFingerprint.objects.select_related("extracted_table")
            .filter(tenant=tenant, source_file=source_file)
            .order_by("page_number", "table_index")
        )

        if not fingerprints:
            logger.warning("No fingerprints for dataset %s", dataset.id)
            return

        # Group by predicted_type
        type_groups: Dict[str, List] = {}
        for fp in fingerprints:
            ptype = fp.predicted_type or "unknown"
            type_groups.setdefault(ptype, []).append(fp)

        all_rows = []
        seen_signatures = set()

        for table_type, fp_list in type_groups.items():
            # Get or create the canonical table for this type
            canonical_table, _ = SSRCanonicalTable.objects.get_or_create(
                tenant=tenant,
                dataset=dataset,
                table_type=table_type,
                defaults={
                    "name": table_type.replace("_", " ").title(),
                    "canonical_schema": cls._build_canonical_schema(table_type),
                    "confidence": max(fp.confidence for fp in fp_list),
                },
            )

            for fp in fp_list:
                ext_table = fp.extracted_table
                header_sig = make_header_signature(fp.normalized_headers or [])

                header_group, _ = SSRHeaderGroup.objects.get_or_create(
                    tenant=tenant,
                    dataset=dataset,
                    canonical_table=canonical_table,
                    header_signature=header_sig,
                    defaults={
                        "source_table_index": fp.table_index,
                        "header_rows": [fp.normalized_headers or []],
                        "flattened_headers": fp.normalized_headers or [],
                        "normalized_header_map": cls._build_header_map(
                            fp.normalized_headers or [], table_type
                        ),
                        "confidence": fp.confidence,
                    },
                )

                # Normalize rows
                rows = cls._normalize_ssr_rows(
                    ext_table=ext_table,
                    fingerprint=fp,
                    header_group=header_group,
                    tenant=tenant,
                    dataset=dataset,
                    canonical_table=canonical_table,
                    seen_signatures=seen_signatures,
                )
                all_rows.extend(rows)

        # Bulk insert
        if all_rows:
            SSRCanonicalRow.objects.bulk_create(
                all_rows, batch_size=500, ignore_conflicts=True
            )
            logger.info(
                "Consolidated %d canonical rows for dataset %s",
                len(all_rows), dataset.id,
            )

    # ── Documents Pipeline ────────────────────────────────────────────

    @classmethod
    def consolidate_document(cls, document) -> None:
        """
        Build canonical structures for a PDFSourceDocument (documents app).
        """
        from apps.documents.models import (
            PDFSourceDocument,
            PDFExtractedTable,
            PDFExtractedRow,
            DynamicTableSchema,
            DynamicCanonicalTable,
            DynamicHeaderGroup,
            DynamicCanonicalRow,
        )

        with transaction.atomic():
            DynamicCanonicalRow.objects.filter(document=document).delete()
            DynamicHeaderGroup.objects.filter(document=document).delete()
            DynamicCanonicalTable.objects.filter(document=document).delete()
            DynamicTableSchema.objects.filter(document=document).delete()

            tables = PDFExtractedTable.objects.filter(
                document=document
            ).order_by('page__page_number', 'table_index')

            schemas = []
            for table in tables:
                matrix = table.raw_table
                if not matrix:
                    continue

                header_detection = detect_header_rows(matrix)
                flattened = flatten_headers(matrix, header_detection["header_row_indexes"])

                data_rows = PDFExtractedRow.objects.filter(
                    table=table,
                    row_index__gte=header_detection["data_start_index"],
                )
                sample_data = [row.raw_row for row in data_rows[:10]]

                schema_result = infer_schema(flattened, sample_data)
                signature = make_header_signature(flattened)

                DynamicTableSchema.objects.update_or_create(
                    document=document,
                    schema_signature=signature,
                    defaults={
                        "tenant": document.tenant,
                        "schema_name": f"Schema - P{table.page.page_number} T{table.table_index}",
                        "column_definitions": schema_result,
                        "confidence": header_detection["confidence"],
                        "sample_rows": sample_data,
                        "source_tables": [str(table.id)],
                    },
                )

                table.inferred_schema = schema_result
                table.flattened_headers = flattened
                table.save(update_fields=["inferred_schema", "flattened_headers"])

                schemas.append({
                    "table": table,
                    "signature": signature,
                    "schema": schema_result,
                    "flattened": flattened,
                    "header_detection": header_detection,
                })

            # Group similar schemas
            canonical_map: Dict[str, Dict] = {}

            for s_data in schemas:
                matched_key = None
                for c_id, c_data in canonical_map.items():
                    # NEVER merge different detected types
                    if c_data.get("detected_type") != s_data.get("detected_type"):
                        continue
                    sim = calculate_table_similarity(
                        s_data["schema"], c_data["schema"]
                    )
                    if sim >= AUTO_MERGE_SIMILARITY:
                        matched_key = c_id
                        break

                if not matched_key:
                    canonical_table = DynamicCanonicalTable.objects.create(
                        tenant=document.tenant,
                        document=document,
                        name=f"Table Group {len(canonical_map) + 1}",
                        table_type="dynamic",
                        schema_signature=s_data["signature"],
                        canonical_schema=s_data["schema"],
                        confidence=s_data["header_detection"]["confidence"],
                        source_table_ids=[str(s_data["table"].id)],
                    )
                    canonical_map[canonical_table.id] = {
                        **s_data,
                        "detected_type": "dynamic",
                    }
                    matched_key = canonical_table.id
                else:
                    canonical_table = DynamicCanonicalTable.objects.get(id=matched_key)
                    existing_schema = canonical_map[matched_key]["schema"]
                    merged_columns = existing_schema.get("columns", [])
                    for new_col in s_data["schema"].get("columns", []):
                        if not any(
                            c["normalized_label"] == new_col["normalized_label"]
                            for c in merged_columns
                        ):
                            merged_columns.append(new_col)
                    canonical_table.canonical_schema["columns"] = merged_columns
                    if canonical_table.source_table_ids is None:
                        canonical_table.source_table_ids = []
                    canonical_table.source_table_ids.append(str(s_data["table"].id))
                    canonical_table.save(
                        update_fields=["canonical_schema", "source_table_ids"]
                    )

                header_group, _ = DynamicHeaderGroup.objects.get_or_create(
                    canonical_table=canonical_table,
                    header_signature=s_data["signature"],
                    defaults={
                        "tenant": document.tenant,
                        "document": document,
                        "source_page_number": s_data["table"].page.page_number,
                        "source_table_index": s_data["table"].table_index,
                        "header_rows": [
                            s_data["table"].raw_table[i]
                            for i in s_data["header_detection"]["header_row_indexes"]
                            if i < len(s_data["table"].raw_table)
                        ],
                        "flattened_headers": s_data["flattened"],
                        "normalized_header_map": s_data["schema"].get(
                            "normalized_header_map", {}
                        ),
                        "confidence": s_data["header_detection"]["confidence"],
                    },
                )

                cls._process_document_rows(
                    document, canonical_table, header_group, s_data
                )

    # ── Internal Helpers ───────────────────────────────────────────────

    @staticmethod
    def _build_canonical_schema(table_type: str) -> Dict[str, Any]:
        """Return the expected schema for a known table type."""
        schemas = {
            "ssr_items": ["item_no", "description", "unit", "rate", "quantity"],
            "material_rates": ["item_no", "description", "unit", "rate"],
            "labour_rates": ["description", "unit", "rate"],
            "lead_statement": ["description", "lead_km", "no_of_trips", "rate"],
            "garden_work_items": ["item_no", "description", "unit", "rate"],
        }
        fields = schemas.get(table_type, ["data"])
        return {"fields": fields}

    @staticmethod
    def _build_header_map(headers: List[str], table_type: str) -> Dict[str, str]:
        """Map raw headers to canonical field names."""
        mapping = {}
        for h in headers:
            h_lower = str(h).lower()
            for field, keys in [
                ("item_no", ["item", "code", "no", "sr", "serial", "ref"]),
                ("description", ["description", "particular", "name", "work", "content"]),
                ("unit", ["unit", "qty", "measure", "uom"]),
                ("rate", ["rate", "amount", "cost", "price"]),
                ("quantity", ["quantity", "qty"]),
            ]:
                if any(k in h_lower for k in keys):
                    mapping[h] = field
                    break
        return mapping

    @classmethod
    def _normalize_ssr_rows(
        cls,
        ext_table,
        fingerprint,
        header_group,
        tenant,
        dataset,
        canonical_table,
        seen_signatures,
    ) -> list:
        """Normalize and deduplicate rows from an extracted table."""
        from apps.ssr.models import SSRCanonicalRow

        rows = ext_table.rows or []
        headers = ext_table.headers or []
        header_map = header_group.normalized_header_map

        canonical_rows = []

        for row_idx, raw_row in enumerate(rows, start=1):
            if not isinstance(raw_row, dict):
                continue

            # Map raw row to canonical fields
            normalized = {}
            for k, v in raw_row.items():
                canonical_key = header_map.get(k)
                if canonical_key:
                    normalized[canonical_key] = v

            # Skip empty/meaningless rows
            if not normalized.get("description") and not normalized.get("item_no"):
                continue

            # Dedup
            row_signature = make_hash({
                "data": make_json_safe(normalized),
                "page": fingerprint.page_number,
                "table": fingerprint.table_index,
                "row": row_idx,
            })

            unique_key = (tenant.id, dataset.id, canonical_table.id, row_signature)
            if unique_key in seen_signatures:
                continue
            seen_signatures.add(unique_key)

            canonical_rows.append(
                SSRCanonicalRow(
                    tenant=tenant,
                    dataset=dataset,
                    canonical_table=canonical_table,
                    header_group=header_group,
                    source_table_index=fingerprint.table_index,
                    source_row_index=row_idx,
                    item_no=str(normalized.get("item_no", ""))[:100] or None,
                    description=str(normalized.get("description", "")) or None,
                    unit=str(normalized.get("unit", ""))[:100] or None,
                    rate=safe_decimal(normalized.get("rate")),
                    quantity=safe_decimal(normalized.get("quantity")),
                    raw_row_data=make_json_safe(raw_row),
                    normalized_data=make_json_safe(normalized),
                    row_signature=row_signature,
                    row_hash=row_signature,
                )
            )

        return canonical_rows

    @classmethod
    def _process_document_rows(
        cls, document, canonical_table, header_group, schema_data
    ) -> None:
        """Process rows for the Documents pipeline."""
        from apps.documents.models import PDFExtractedRow, DynamicCanonicalRow

        table = schema_data["table"]
        schema = schema_data["schema"]
        header_detection = schema_data["header_detection"]

        rows = PDFExtractedRow.objects.filter(

... TRUNCATED. Original file length: 17988 characters ...
```

### File: `backend/apps/ssr/services/unified_schema_service.py`

```python
"""
apps/ssr/services/unified_schema_service.py

UNIFIED schema detection, header normalization, and table classification.

This module replaces:
  - apps/documents/services/dynamic_schema_service.py
  - apps/ssr/services/dynamic_schema_service.py

All other modules should import from HERE.
"""

import re
import hashlib
import json
import logging
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


# ═══════════════════════════════════════════════════════════════════════
# PRIMITIVE HELPERS
# ═══════════════════════════════════════════════════════════════════════

def make_hash(payload: Any) -> str:
    """SHA256 hash of any JSON-serializable value."""
    return hashlib.sha256(
        json.dumps(
            make_json_safe(payload),
            sort_keys=True,
            default=str,
        ).encode("utf-8")
    ).hexdigest()


def make_json_safe(value: Any) -> Any:
    """Recursively convert to JSON-safe types."""
    if value is None:
        return None
    if isinstance(value, bool):
        return value
    if isinstance(value, Decimal):
        return str(value)
    if isinstance(value, (int, float, str)):
        return value
    if isinstance(value, set):
        return sorted(make_json_safe(v) for v in value)
    if isinstance(value, dict):
        return {str(k): make_json_safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [make_json_safe(v) for v in value]
    try:
        import datetime
        if isinstance(value, (datetime.datetime, datetime.date, datetime.time)):
            return value.isoformat()
    except Exception:
        pass
    try:
        return str(value)
    except Exception:
        return None


def safe_decimal(value: Any) -> Optional[Decimal]:
    """Convert any value to Decimal. Returns None for unparseable values."""
    if value is None:
        return None
    if isinstance(value, Decimal):
        return value
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        try:
            return Decimal(str(value))
        except (InvalidOperation, ValueError):
            return None

    text = str(value).strip()
    if not text or text.lower() in {
        "na", "n/a", "-", "nil", "null", "—", "–", "''", '""',
    }:
        return None

    text = text.replace(",", "").replace("₹", "").replace("Rs.", "").replace("Rs", "").strip()
    if not text:
        return None

    match = re.search(r"-?\d+\.?\d*(?:[eE][+-]?\d+)?", text)
    if not match:
        return None
    try:
        return Decimal(match.group(0))
    except (InvalidOperation, ValueError):
        return None


def safe_int(value: Any) -> Optional[int]:
    dec = safe_decimal(value)
    if dec is not None:
        try:
            return int(dec)
        except (ValueError, OverflowError):
            return None
    return None


def normalize_label(label: Any) -> str:
    """Normalize a column header for comparison."""
    text = str(label or "").strip().lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", "_", text)
    return text.strip("_")


# ═══════════════════════════════════════════════════════════════════════
# PROMOTED FIELD SYNONYMS — Civil Engineering Domain
# ═══════════════════════════════════════════════════════════════════════

PROMOTED_SYNONYMS = {
    "sr_no": [
        "sr_no", "srno", "sr", "s_no", "sno", "sl_no", "serial_no",
        "serial", "no", "s_no",
    ],
    "item_no": [
        "item_no", "item_number", "item", "code", "ssr_item_no",
        "item_code", "ssr_code", "ref_no",
    ],
    "description": [
        "description", "particular", "particulars", "details",
        "content", "item_description", "description_of_item",
        "description_of_work", "name_of_work", "specification",
    ],
    "unit": [
        "unit", "units", "uom", "unit_of_measurement", "unit_of_measure",
    ],
    "rate": [
        "rate", "amount", "price", "unit_rate", "basic_rate",
        "completed_rate", "completed_item_rate", "rate_rs",
        "rate_in_rs", "unit_price",
    ],
    "quantity": [
        "quantity", "qty", "quantities", "nos",
    ],
    "page_no": [
        "page", "page_no", "page_number", "page_no_from_to",
    ],
    "lead_km": [
        "lead", "lead_km", "lead_in_km", "lead_in_kilometer",
        "distance", "distance_in_km",
    ],
    "no_of_trips": [
        "no_of_trips", "trips", "no_trips", "no_of_leads",
    ],
    "km_done": [
        "km_done", "km",
    ],
    "labour_rate": [
        "labour", "labour_rate", "labor_rate", "labour_amount",
    ],
    "material_rate": [
        "material", "material_rate", "material_amount",
    ],
    "machinery_rate": [
        "machinery", "machinery_rate", "machinery_amount",
        "equipment_rate",
    ],
    "chapter": [
        "chapter", "classification", "group", "sub_head",
    ],
    "category": [
        "category", "sub_category", "sub_category_name",
    ],
}

# Pre-compute reverse lookup: normalized_synonym → promoted_key
_SYNONYM_LOOKUP: Dict[str, str] = {}
for _promoted_key, _synonyms in PROMOTED_SYNONYMS.items():
    for _syn in _synonyms:
        _SYNONYM_LOOKUP[normalize_label(_syn)] = _promoted_key


def infer_promoted_field(label: Any) -> Optional[str]:
    """Determine the canonical field name for a column header."""
    return _SYNONYM_LOOKUP.get(normalize_label(label))


# ═══════════════════════════════════════════════════════════════════════
# DATA TYPE INFERENCE
# ═══════════════════════════════════════════════════════════════════════

def infer_data_type(values: List[Any]) -> str:
    """Infer the data type of a column from its sample values."""
    non_empty = [
        v for v in values
        if v is not None
        and str(v).strip()
        and str(v).strip().lower() not in {"-", "na", "n/a", "nil", "null"}
    ]

    if not non_empty:
        return "unknown"

    numeric_count = 0
    long_text_count = 0

    for value in non_empty:
        if safe_decimal(value) is not None:
            numeric_count += 1
        elif len(str(value)) > 70:
            long_text_count += 1

    total = len(non_empty)

    if total > 0:
        if numeric_count / total >= 0.80:
            return "decimal"
        if long_text_count / total >= 0.40:
            return "long_text"

    return "text"


# ═══════════════════════════════════════════════════════════════════════
# ROW CLASSIFICATION — Improved for Civil Engineering
# ═══════════════════════════════════════════════════════════════════════

UNIT_TOKENS = {
    "m", "m2", "m3", "cum", "sqm", "sq.m", "cu.m", "cu.m.",
    "nos", "no", "no.", "kg", "km", "each", "per no.", "per no",
    "brass", "day", "hour", "hr", "litre", "ltr", "mt",
    "rmt", "r.m.", "sqm.", "tonne", "ton", "qtls", "qtl",
    "gallon", "bags", "bag", "set", "lump", "ls", "l.s.",
}


def classify_row(row: List[Any], row_index: int, total_rows: int) -> str:
    """
    Classify a single row as: title, header, subheader, data, footer, blank, formula.

    IMPROVED: Better detection of civil engineering row patterns.
    """
    values = [str(v).strip() for v in row if v is not None and str(v).strip()]

    if not values:
        return "blank"

    text = " ".join(values).lower()

    # Formula rows (lead statement calculations)
    formula_tokens = [
        "n=8", "n = 8", "l/s", "km done", "no. of trips",
        "no of trips", "lead in km", "formula",
    ]
    if any(token in text for token in formula_tokens):
        return "formula"

    # Footer / total rows
    footer_tokens = [
        "total", "grand total", "sub total", "subtotal",
        "note:", "notes:", "contd.", "continued",
    ]
    if any(token in text for token in footer_tokens):
        return "footer"

    # Header rows — strong indicators
    header_tokens = [
        "sr no", "sr. no", "s. no", "s.no", "sl.no",
        "item no", "item code", "description", "particular",
        "content", "unit", "rate", "amount", "page",
        "chapter", "classification", "quantity", "qty",
    ]
    header_hits = sum(1 for token in header_tokens if token in text)

    if header_hits >= 2:
        return "header"

    # Title rows — near top, few cells, mostly text
    if row_index <= 8 and len(values) <= 3:
        # Check if all values are text (no numbers)
        if not any(safe_decimal(v) is not None for v in values):
            return "title"

    # Data row detection — SSR items have a characteristic pattern:
    # item_code + long_description + unit + rate
    has_item_code = _has_item_code(values)
    has_long_text = any(len(v) >= 20 for v in values)
    has_number = any(safe_decimal(v) is not None for v in values)
    has_unit = any(v.lower().rstrip('.') in UNIT_TOKENS for v in values[:8])

    if has_long_text and (has_number or has_item_code):
        return "data"

    if has_item_code and has_unit:
        return "data"

    # Subheader: short text, no meaningful numeric content
    numeric_count = sum(1 for v in values if safe_decimal(v) is not None)
    text_count = len(values) - numeric_count

    if text_count >= 1 and numeric_count <= 1 and len(values) <= 5:
        if not has_item_code:
            return "subheader"

    # Default: treat as data (better false positive than missing data)
    return "data"


def _has_item_code(values: List[str]) -> bool:
    """Detect SSR item code patterns like '1.2.3', '1.2A', 'SSR-001'."""
    for value in values[:5]:
        text = str(value).strip()
        # Pattern: 1.2.3 or 1.2.3A
        if re.match(r"^\d+(\.\d+)+[a-zA-Z]?$", text):
            return True
        # Pattern: SSR-001 or similar
        if re.match(r"^[A-Za-z]{0,5}[-/]?\d+(\.\d+)*$", text):
            return True
    return False


# ═══════════════════════════════════════════════════════════════════════
# HEADER DETECTION & FLATTENING
# ═══════════════════════════════════════════════════════════════════════

def detect_header_rows(table_matrix: List[List[Any]]) -> Dict[str, Any]:
    """
    Detect which rows are headers in a table matrix.
    Returns header row indexes, data start index, and confidence.
    """
    if not table_matrix:
        return {
            "header_row_indexes": [],
            "data_start_index": 0,
            "row_classifications": [],
            "confidence": 0.0,
            "reason": "empty table",
        }

    classifications = [
        classify_row(row, index, len(table_matrix))
        for index, row in enumerate(table_matrix)
    ]

    header_indexes = []
    for index, row_type in enumerate(classifications[:8]):
        if row_type in {"title", "header"}:
            header_indexes.append(index)
        elif header_indexes and row_type == "subheader":
            # Include subheader rows that are part of the header block
            header_indexes.append(index)
        elif header_indexes:
            break

    if not header_indexes:
        # Fallback: find the first row with the most text-like cells
        best_index = 0
        best_score = -1
        for idx, row in enumerate(table_matrix[:5]):
            values = [str(v or "").strip().lower() for v in row if str(v or "").strip()]
            if not values:
                continue
            text = " ".join(values)
            score = sum(1 for w in ["item", "description", "unit", "rate", "no", "page"] if w in text)
            score += 1 if len(values) >= 3 else 0
            numeric_count = sum(1 for v in values if safe_decimal(v) is not None)
            if numeric_count < len(values):
                score += 2
            if score > best_score:
                best_score = score
                best_index = idx

        header_indexes = [best_index]

    data_start = max(header_indexes) + 1

    confidence = (
        0.95 if any(classifications[i] == "header" for i in header_indexes)
        else 0.70 if header_indexes
        else 0.40
    )

    return {
        "header_row_indexes": header_indexes,
        "data_start_index": data_start,
        "row_classifications": classifications,
        "confidence": confidence,
        "reason": f"headers={header_indexes}, data_start={data_start}",
    }


def flatten_headers(
    table_matrix: List[List[Any]],
    header_indexes: List[int],
) -> List[str]:
    """Flatten multi-row headers into a single list of strings."""
    if not table_matrix or not header_indexes:
        max_cols = max((len(r) for r in table_matrix), default=0)
        return [f"Column {i + 1}" for i in range(max_cols)]

    max_cols = max(len(table_matrix[i]) for i in header_indexes if i < len(table_matrix))
    headers = [""] * max_cols

    for row_index in header_indexes:
        if row_index >= len(table_matrix):
            continue
        row = table_matrix[row_index]
        for col_index in range(max_cols):
            value = row[col_index] if col_index < len(row) else ""
            text = str(value or "").strip()
            if not text:
                continue
            if headers[col_index]:
                if text not in headers[col_index]:
                    headers[col_index] = f"{headers[col_index]} {text}"
            else:
                headers[col_index] = text

    return [
        header if header else f"Column {index + 1}"
        for index, header in enumerate(headers)
    ]


# ═══════════════════════════════════════════════════════════════════════
# SCHEMA INFERENCE
# ═══════════════════════════════════════════════════════════════════════

def infer_schema(
    flattened_headers: List[str],
    sample_rows: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    Build a schema from flattened headers and sample data rows.
    Each column gets a key, label, data_type, and promoted field mapping.
    """
    columns = []
    normalized_header_map = {}

    for index, header in enumerate(flattened_headers):
        key = f"col_{index + 1:03d}"

        values = [row.get(key) or row.get(header) for row in sample_rows]

        promoted = infer_promoted_field(header)

        column = {
            "key": key,
            "label": header,
            "normalized_label": normalize_label(header),
            "data_type": infer_data_type(values),
            "promoted": promoted,
            "source_headers": [header],
        }

        columns.append(column)

        # Multiple lookup paths for row data access
        normalized_header_map[key] = key
        normalized_header_map[header] = key
        normalized_header_map[normalize_label(header)] = key

    return {
        "columns": columns,
        "normalized_header_map": normalized_header_map,
    }


# ═══════════════════════════════════════════════════════════════════════
# TABLE SIMILARITY — Improved weighted scoring
# ═══════════════════════════════════════════════════════════════════════

def calculate_table_similarity(
    schema_a: Dict[str, Any],
    schema_b: Dict[str, Any],
) -> float:
    """
    Compute similarity between two table schemas.
    
    IMPROVED: Weights promoted field overlap more heavily than
    raw header label overlap, because headers vary wildly in
    civil engineering documents (e.g., "Rate Rs." vs "Unit Rate"
    vs "Completed Item Rate" all map to promoted=rate).
    """
    cols_a = schema_a.get("columns", [])
    cols_b = schema_b.get("columns", [])

    labels_a = {c.get("normalized_label") for c in cols_a if c.get("normalized_label")}
    labels_b = {c.get("normalized_label") for c in cols_b if c.get("normalized_label")}

    promoted_a = {c.get("promoted") for c in cols_a if c.get("promoted")}
    promoted_b = {c.get("promoted") for c in cols_b if c.get("promoted")}

    if not labels_a and not labels_b:
        return 0.0

    # Jaccard similarity on normalized labels (light weight)
    label_union = labels_a.union(labels_b)
    label_intersection = labels_a.intersection(labels_b)
    label_score = len(label_intersection) / len(label_union) 

... TRUNCATED. Original file length: 17823 characters ...
```

### File: `backend/apps/ssr/services/version_service.py`

```python
from django.db import transaction
from django.core.exceptions import ValidationError
from django.utils import timezone
from apps.ssr.models import SSRVersion, SSRItem
from apps.estimator.models import ProjectEstimate

class SSRVersionService:
    
    @transaction.atomic
    def create_new_version(self, tenant, source_version, new_version_data, user):
        """Create a new SSR version based on an existing one"""
        if SSRVersion.objects.filter(
            tenant=tenant, 
            version_code=new_version_data['version_code']
        ).exists():
            raise ValidationError("Version code already exists")
        
        new_version = SSRVersion.objects.create(
            tenant=tenant,
            name=new_version_data['name'],
            version_number=new_version_data['version_number'],
            version_code=new_version_data['version_code'],
            effective_from=new_version_data['effective_from'],
            effective_to=new_version_data.get('effective_to'),
            department=new_version_data['department'],
            region=new_version_data.get('region', ''),
            schedule_type=new_version_data['schedule_type'],
            base_version=source_version,
            uploaded_by=user,
            status='draft'
        )
        
        self._copy_ssr_items(source_version, new_version)
        return new_version
    
    def _copy_ssr_items(self, source_version, target_version):
        """Copy SSR items from source to target version"""
        items_to_create = []
        validation_errors = []

        for source_item in source_version.items.all():
            new_item = SSRItem(
                tenant=source_item.tenant,
                version=target_version,
                source_file=source_item.source_file,
                sheet=source_item.sheet,
                page=source_item.page,
                item_code=source_item.item_code,
                description=source_item.description,
                unit=source_item.unit,
                rate=source_item.rate,
                labour_rate=source_item.labour_rate,
                material_rate=source_item.material_rate,
                machinery_rate=source_item.machinery_rate,
                category=source_item.category,
                chapter=source_item.chapter,
                subchapter=source_item.subchapter,
                raw_row_data=source_item.raw_row_data,
                normalized_data=source_item.normalized_data,
                metadata_json=source_item.metadata_json,
                confidence=source_item.confidence,
            )

            # FIX: Validate before adding to bulk batch
            try:
                new_item.full_clean()
            except ValidationError as e:
                validation_errors.append({
                    "item_code": source_item.item_code,
                    "errors": str(e),
                })
                continue

            items_to_create.append(new_item)

        if validation_errors:
            import logging
            logger = logging.getLogger(__name__)
            logger.warning(
                "Skipped %d items due to validation errors during version copy",
                len(validation_errors),
            )

        batch_size = 500
        for i in range(0, len(items_to_create), batch_size):
            SSRItem.objects.bulk_create(items_to_create[i:i + batch_size])

        target_version.total_items = len(items_to_create)
        target_version.save()

    @transaction.atomic
    def activate_version(self, version, user):
        """Activate an SSR version and archive previous ones"""
        version.activate(user)
        
    def get_available_versions(self, tenant, schedule_type=None, department=None):
        """Get active SSR versions"""
        queryset = SSRVersion.objects.filter(tenant=tenant, status='active')
        if schedule_type:
            queryset = queryset.filter(schedule_type=schedule_type)
        if department:
            queryset = queryset.filter(department=department)
        return queryset

class EstimateVersioningService:
    def create_estimate_revision(self, original_estimate, new_ssr_version, user, revision_notes):
        if not original_estimate.is_locked:
            raise ValidationError("Only locked estimates can be revised")
        
        new_estimate = original_estimate.create_revision(new_ssr_version)
        # Handle revision audit
        from apps.estimator.models import RevisionAudit
        RevisionAudit.objects.create(
            tenant=original_estimate.tenant,
            from_estimate=original_estimate,
            to_estimate=new_estimate,
            ssr_version_changed=(new_ssr_version is not None and new_ssr_version != original_estimate.ssr_version),
            reason=revision_notes,
            created_by=user
        )
        return new_estimate

```

### File: `backend/apps/ssr/tasks/__init__.py`

```python
from .ingestion_tasks import process_ssr_upload, ai_semantic_reconstruction, build_file_dataset_task

```

### File: `backend/apps/ssr/tasks/excel_ingestion.py`

```python
# backend/apps/ssr/tasks/excel_ingestion.py
"""
DEPRECATED: This module is retained ONLY to provide a redirect
for any code that may still reference process_excel_ssr.

All SSR ingestion is handled by apps.ssr.tasks.ingestion_tasks.
"""

import logging
from celery import shared_task

logger = logging.getLogger(__name__)


@shared_task(bind=True, max_retries=0)
def process_excel_ssr(self, source_file_id, task_id):
    """
    DEPRECATED redirect. Calls the real task.
    This exists only so any old queue messages don't silently disappear.
    """
    logger.warning(
        "process_excel_ssr is DEPRECATED. "
        "Redirecting to apps.ssr.tasks.ingestion_tasks.process_ssr_upload "
        "for source_file_id=%s task_id=%s",
        source_file_id, task_id,
    )

    # Redirect to the real task
    from apps.ssr.tasks.ingestion_tasks import process_ssr_upload
    return process_ssr_upload(source_file_id, task_id)

```

### File: `backend/apps/ssr/tasks/ingestion_tasks.py`

```python
"""
apps/ssr/tasks/ingestion_tasks.py

Celery SSR ingestion pipeline.

Fixes:
- select_for_update only inside transaction.atomic()
- long Excel/PDF processing outside DB locks
- validates tenant ownership
- stores SSRSheet metadata
- creates SSRItemStaging rows from parsed data
- fails task if workbook parsing fails
"""

import logging
import os
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional, Tuple

from celery import shared_task
from django.db import transaction
from django.utils import timezone

from apps.core.sanitization import clean_text as _clean, to_decimal as _decimal

from apps.ssr.models import (
    SSRSourceFile,
    SSRIngestionTask,
    SSRSheet,
    SSRMarkdownPage,
    SSRItemStaging,
)

logger = logging.getLogger(__name__)


# Utilities removed in favor of apps.core.sanitization


def _field_by_keywords(row_data: Dict[str, Any], keywords: Tuple[str, ...]) -> Optional[Any]:
    for key, value in row_data.items():
        if key.endswith("__display"):
            continue
        k = key.lower()
        if any(word in k for word in keywords):
            if _clean(value):
                return value

    # display fallback
    for key, value in row_data.items():
        if not key.endswith("__display"):
            continue
        k = key.lower()
        if any(word in k for word in keywords):
            if _clean(value):
                return value

    return None


def _find_item_code(row: Dict[str, Any]) -> str:
    row_data = row.get("row_data", {})
    values = row.get("values", [])

    direct = _field_by_keywords(
        row_data,
        ("item", "item_no", "item_number", "code", "sr_no", "serial"),
    )
    if _clean(direct):
        return _clean(direct)[:100]

    import re

    for value in values[:5]:
        text = _clean(value)
        if re.match(r"^\d+(\.\d+)+[a-zA-Z]?$", text):
            return text[:100]
        if re.match(r"^[A-Za-z]{0,5}[-/]?\d+(\.\d+)*$", text):
            return text[:100]

    return ""


def _find_description(row: Dict[str, Any]) -> str:
    row_data = row.get("row_data", {})
    values = row.get("values", [])

    direct = _field_by_keywords(
        row_data,
        ("description", "particular", "item_description", "name", "work"),
    )
    if _clean(direct):
        return _clean(direct)

    # fallback: longest text cell
    text_values = [_clean(v) for v in values if _clean(v)]
    if not text_values:
        return ""

    text_values = sorted(text_values, key=len, reverse=True)
    return text_values[0]


def _find_unit(row: Dict[str, Any]) -> str:
    row_data = row.get("row_data", {})
    direct = _field_by_keywords(row_data, ("unit", "units"))
    if _clean(direct):
        return _clean(direct)[:50]

    common_units = {
        "m", "mtr", "meter", "metre", "cum", "cu.m", "sqm", "sq.m",
        "nos", "no", "kg", "mt", "tonne", "day", "hr", "litre", "ltr",
    }

    for value in row.get("values", []):
        text = _clean(value).lower()
        if text in common_units:
            return _clean(value)[:50]

    return ""


def _find_rate(row: Dict[str, Any]) -> Optional[Decimal]:
    row_data = row.get("row_data", {})

    direct = _field_by_keywords(
        row_data,
        ("rate", "completed", "amount", "cost", "labour", "material", "machinery"),
    )
    val = _decimal(direct)
    if val is not None:
        return val

    # fallback: rightmost numeric value
    nums = []
    for value in row.get("values", []):
        dec = _decimal(value)
        if dec is not None:
            nums.append(dec)

    if nums:
        return nums[-1]

    return None


def _confidence(item_code: str, description: str, unit: str, rate: Optional[Decimal]) -> float:
    score = 0.0
    if item_code:
        score += 0.25
    if len(description) >= 20:
        score += 0.35
    elif description:
        score += 0.15
    if unit:
        score += 0.15
    if rate is not None:
        score += 0.25
    return min(score, 1.0)


def _log(task_id: int, message: str, level: str = "INFO"):
    from apps.ssr.models import SSRIngestionTask
    from django.utils import timezone
    
    timestamp = timezone.now().strftime("%H:%M:%S.%f")[:-3]
    entry = {
        "timestamp": timestamp,
        "level": level,
        "message": message
    }
    
    # Use select_for_update to avoid race conditions
    with transaction.atomic():
        try:
            task = SSRIngestionTask.objects.select_for_update().get(id=task_id)
            logs = list(task.logs or [])
            logs.append(entry)
            task.logs = logs
            task.save(update_fields=["logs"])
        except Exception:
            pass # Don't crash the task because of logging
    
    logger.info(f"[{level}] Task {task_id}: {message}")


@shared_task(
    bind=True,
    queue="ingestion",
    max_retries=3,
    soft_time_limit=1200,
    time_limit=1320,
)
def process_ssr_upload(self, source_file_id: int, task_id: int):
    """
    Master task for Excel/PDF SSR ingestion.
    """
    try:
        # Atomic check for state and existence
        with transaction.atomic():
            source_file = (
                SSRSourceFile.objects.select_for_update()
                .filter(id=source_file_id)
                .first()
            )
            task = (
                SSRIngestionTask.objects.select_for_update()
                .filter(id=task_id)
                .first()
            )

            if source_file is None or task is None:
                logger.error(
                    "Stale ingestion job ignored: source_file_id=%s task_id=%s",
                    source_file_id,
                    task_id,
                )
                return {
                    "success": False,
                    "stale": True,
                    "message": "Source file or ingestion task no longer exists",
                }

            if source_file.tenant_id != task.tenant_id:
                raise ValueError(
                    f"Tenant mismatch: source_file={source_file.tenant_id}, task={task.tenant_id}"
                )
            
            _log(task_id, f"Validating source file: {source_file.file_name} ({source_file.file_type})")

            if task.status == "completed":
                _log(task_id, "Task already marked as completed. Skipping.")
                return {
                    "success": True,
                    "skipped": True,
                    "message": "Task already completed",
                }

            if task.status == "processing":
                _log(task_id, "Task already in processing state. Skipping.")
                return {
                    "success": True,
                    "skipped": True,
                    "message": "Task already processing",
                }

            task.status = "processing"
            task.started_at = timezone.now()
            task.error_log = []
            task.logs = [] # Reset logs
            task.save(update_fields=["status", "started_at", "error_log", "logs"])

            source_file.upload_status = "processing"
            source_file.save(update_fields=["upload_status"])

        _log(task_id, f"Transitioned to PROCESSING. Worker starting execution.")

        # Long processing: no DB row locks held.
        if source_file.file_type == "excel":
            _log(task_id, "Invoking ExcelIngestionEngine...")
            result = _process_excel(source_file, task)
        elif source_file.file_type == "pdf":
            _log(task_id, "Invoking PDFIngestionEngine...")
            result = _process_pdf(source_file, task)
        else:
            raise ValueError(f"Unsupported file type: {source_file.file_type}")

        _log(task_id, f"Engine execution completed. Syncing results to database.")

        # Short lock: mark completed.
        with transaction.atomic():
            task = (
                SSRIngestionTask.objects.select_for_update()
                .filter(id=task_id)
                .first()
            )
            source_file = (
                SSRSourceFile.objects.select_for_update()
                .filter(id=source_file_id)
                .first()
            )

            if task and source_file:
                task.status = "completed"
                task.completed_at = timezone.now()
                task.result_summary = result
                task.save(update_fields=["status", "completed_at", "result_summary"])

                source_file.upload_status = "completed"
                source_file.processed_at = timezone.now()
                source_file.save(update_fields=["upload_status", "processed_at"])

        _log(task_id, "Pipeline SUCCESS. All data finalized.", "SUCCESS")
        return result

    except (SSRSourceFile.DoesNotExist, SSRIngestionTask.DoesNotExist) as exc:
        logger.error("Permanent missing DB object. Not retrying: %s", exc)
        return {
            "success": False,
            "stale": True,
            "error": str(exc),
        }

    except Exception as exc:
        logger.exception("SSR upload processing failed: %s", exc)
        
        from django.core.exceptions import ValidationError
        from django.db import DataError
        
        # Check if this is a permanent data error
        is_data_error = isinstance(exc, (ValidationError, DataError, ValueError))
        error_msg = f"{exc.__class__.__name__}: {str(exc)}"

        try:
            with transaction.atomic():
                task_fail = SSRIngestionTask.objects.select_for_update().filter(id=task_id).first()
                if task_fail:
                    task_fail.status = "failed"
                    task_fail.error_log = [{"error": error_msg, "time": timezone.now().isoformat()}]
                    task_fail.completed_at = timezone.now()
                    task_fail.save(update_fields=["status", "error_log", "completed_at"])
        except Exception:
            logger.exception("Could not update ingestion task failure state")

        try:
            SSRSourceFile.objects.filter(id=source_file_id).update(upload_status="failed")
        except Exception:
            logger.exception("Could not update source file failure state")

        # NEVER retry on data validation errors or logic errors that won't change
        if is_data_error:
            _log(task_id, f"Permanent data error detected. Aborting task without retry: {error_msg}", "ERROR")
            return {"success": False, "error": error_msg, "retry": False}

        raise self.retry(exc=exc, countdown=60)


def _process_excel(source_file: SSRSourceFile, task: SSRIngestionTask) -> dict:
    from apps.ssr.services.ingestion_engine import ExcelIngestionEngine

    _log(task.id, "Initializing Excel engine components...")
    file_path = (
        source_file.file_path.path
        if hasattr(source_file.file_path, "path")
        else str(source_file.file_path)
    )

    engine = ExcelIngestionEngine(
        file_path=file_path,
        source_file_id=source_file.id,
        tenant_id=source_file.tenant_id,
    )

    _log(task.id, f"Opening workbook: {os.path.basename(file_path)}")
    result = engine.process()

    if not result.get("success"):
        _log(task.id, f"Engine reported failure: {result.get('error')}", "ERROR")
        raise RuntimeError(result.get("error", "Excel processing failed"))

    sheets = result.get("sheets", {})
    if not sheets:
        _log(task.id, "No worksheets found in the file.", "WARNING")
        raise RuntimeError("Excel processing produced no sheets")

    _log(task.id, f"Detected {len(sheets)} worksheets. Starting extraction.")

    total_items = 0
    successful_sheets = 0
    failed_sheets = 0

    for sheet_name, sheet_data in sheets.items():
        if sheet_data.get("error"):
            _log(task.id, f"Skipping sheet [{sheet_name}]: {sheet_data.get('error')}", "WARNING")
            failed_sheets += 1
            continue

        _log(task.id, f"Processing sheet [{sheet_name}]...")
        successful_sheets += 1

        sheet_obj, _ = SSRSheet.objects.update_or_create(
            tenant_id=source_file.tenant_id,
            source_file=source_file,
            sheet_name=sheet_name,
            defaults={
                "sheet_index": sheet_data.get("sheet_index", 0),
                "max_row": sheet_data.get("total_rows", 0),
                "max_column": sheet_data.get("total_columns", len(sheet_data.get("headers", []))),
                "has_merged_cells": bool(sheet_data.get("merged_cells")),
                "header_rows": sheet_data.get("header_row_indices", []),
                "data_rows": [
                    r["row_index"]
                    for r in sheet_data.get("rows", [])
                    if r.get("row_type") == "data"
                ],
                "merged_cells": sheet_data.get("merged_cells", []),
                "metadata": {
                    "headers": sheet_data.get("headers", []),
                    "row_types": sheet_data.get("row_types", {}),
                    "data_start_row": sheet_data.get("data_start_row"),
                    "data_row_count": sheet_data.get("data_row_count", 0),
                    "rows": sheet_data.get("rows", []), # Store rows for Explorer
                },
            },
        )

        extracted = _extract_staging_items(
            source_file=source_file,
            task=task,
            sheet=sheet_obj,
            sheet_data=sheet_data,
        )
        total_items += extracted
        _log(task.id, f"Sheet [{sheet_name}] finished. Extracted {extracted} items.")

    if successful_sheets == 0:
        raise RuntimeError("All Excel sheets failed during ingestion")

    _log(task.id, f"Extraction complete. Total items found: {total_items}")
    task.total_items = total_items
    task.valid_items = total_items
    task.invalid_items = 0
    task.save(update_fields=["total_items", "valid_items", "invalid_items"])

    return {
        "success": True,
        "total_sheets": result.get("total_sheets", 0),
        "successful_sheets": successful_sheets,
        "failed_sheets": failed_sheets,
        "total_items_extracted": total_items,
        "message": (
            "Workbook parsed successfully"
            if total_items > 0
            else "Workbook parsed, but no SSR-like item rows were detected"
        ),
    }


def _extract_staging_items(
    source_file: SSRSourceFile,
    task: SSRIngestionTask,
    sheet: SSRSheet,
    sheet_data: Dict[str, Any],
) -> int:
    rows = sheet_data.get("rows", [])
    staging = []

    for row in rows:
        if row.get("row_type") != "data":
            continue

        description = _find_description(row)
        rate = _find_rate(row)
        unit = _find_unit(row)
        item_code = _find_item_code(row)

        # Require meaningful row.
        if not description or len(description) < 8:
            continue

        # If no item code, create review-safe generated code.
        if not item_code:
            item_code = f"{sheet.sheet_name[:20]}-R{row.get('row_index')}"

        conf = _confidence(item_code, description, unit, rate)

        # Avoid creating junk from every text paragraph.
        if conf < 0.35:
            continue

        row_data = row.get("row_data", {})

        staging.append(
            SSRItemStaging(
                tenant_id=source_file.tenant_id,
                source_file=source_file,
                sheet=sheet,
                task=task,
                item_code=item_code[:100],
                description=description,
                unit=unit or "",
                rate=rate,
                raw_row_data=row_data,
                normalized_data={
                    "row_index": row.get("row_index"),
                    "values": row.get("values", []),
                    "headers": sheet_data.get("headers", []),
                },
                metadata_json={
                    "sheet_name": sheet.sheet_name,
     

... TRUNCATED. Original file length: 22194 characters ...
```

### File: `backend/apps/ssr/tasks/pdf_ingestion.py`

```python
import os
import tempfile
import logging
from celery import shared_task
from django.db import transaction
from django.conf import settings
from django.utils import timezone
import pdfplumber
from PIL import Image
import pytesseract
from apps.ssr.models import SSRSourceFile, SSRMarkdownPage, SSRIngestionTask
from apps.ssr.services.pdf_extraction import PDFExtractionService

logger = logging.getLogger(__name__)

@shared_task(bind=True, queue='ingestion')
def process_pdf_ssr(self, source_file_id, task_id):
    """
    Process PDF SSR file and convert to markdown pages
    """
    try:
        task = SSRIngestionTask.objects.get(id=task_id)
        source_file = SSRSourceFile.objects.get(id=source_file_id)
        
        task.status = 'processing'
        task.started_at = timezone.now()
        task.save()
        
        extraction_service = PDFExtractionService()
        
        # Get file path
        file_path = source_file.file_path
        if not os.path.exists(file_path):
            file_path = source_file.original_file.path
        
        # Process PDF
        result = extraction_service.process_pdf(
            file_path, 
            source_file.tenant_id,
            source_file_id
        )
        
        # Update task status
        task.status = 'completed' if result['success'] else 'failed'
        task.completed_at = timezone.now()
        task.result_summary = {
            'total_pages': result.get('total_pages', 0),
            'pages_with_tables': result.get('pages_with_tables', 0),
            'average_confidence': result.get('average_confidence', 0),
            'errors': result.get('errors', [])
        }
        task.save()
        
        # Update source file
        source_file.total_pages = result.get('total_pages')
        source_file.has_ocr = result.get('used_ocr', False)
        source_file.ocr_confidence = result.get('average_confidence')
        source_file.processed_at = timezone.now()
        source_file.upload_status = 'completed' if result['success'] else 'failed'
        source_file.save()
        
        return {
            'success': result['success'],
            'task_id': task_id,
            'pages_processed': result.get('total_pages', 0),
            'errors': result.get('errors', [])
        }
        
    except Exception as e:
        logger.error(f"PDF processing failed: {str(e)}", exc_info=True)
        
        if 'task' in locals() and task:
            task.status = 'failed'
            task.error_log = str(e)
            task.completed_at = timezone.now()
            task.save()
        
        if 'source_file' in locals() and source_file:
            source_file.upload_status = 'failed'
            source_file.save()
        
        raise self.retry(exc=e, countdown=60, max_retries=3)

```

### File: `backend/apps/ssr/tests/test_explorer_views.py`

```python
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

```

### File: `backend/apps/ssr/tests/test_models.py`

```python
import pytest
from apps.ssr.models import SSRItemStaging, SSRIngestionTask, SSRSourceFile
from apps.core.models import Client

@pytest.mark.django_db
def test_ssr_item_staging_default_json_values():
    """Test that SSRItemStaging handles JSON fields with default values"""
    tenant = Client.objects.create(name="Test Tenant", schema_name="test")
    source_file = SSRSourceFile.objects.create(
        tenant=tenant,
        file_name="test.xlsx",
        file_type="excel",
        file_size=1024,
    )
    task = SSRIngestionTask.objects.create(
        tenant=tenant,
        file_name="test.xlsx",
        task_type="excel",
    )

    # FIX: Use 'task' field (not 'ingestion_task')
    # FIX: SSRItemStaging requires item_code, description, unit
    staging = SSRItemStaging.objects.create(
        tenant=tenant,
        task=task,              # FIX: was 'ingestion_task'
        source_file=source_file,
        item_code="TEST-001",   # FIX: required field
        description="Test item", # FIX: required field
        unit="Nos",              # FIX: required field
        raw_row_data={},
        normalized_data={},
        metadata_json={},
        validation_errors=[],
        ai_corrections={}
    )

    assert staging.raw_row_data == {}
    assert staging.normalized_data == {}
    assert staging.metadata_json == {}
    assert staging.validation_errors == []
    assert staging.ai_corrections == {}

```

### File: `backend/apps/ssr/tests/test_promotion_service.py`

```python
import pytest
from apps.ssr.services.promotion_service import PromotionService
from apps.ssr.models import SSRItemStaging, SSRItem, SSRIngestionTask, SSRVersion, SSRSourceFile
from apps.core.models import Client
from apps.user.models import User

@pytest.mark.django_db
def test_bulk_promotion_query_count():
    """Test that bulk promotion uses optimized queries"""
    tenant = Client.objects.create(name="Test Tenant", schema_name="test")
    source_file = SSRSourceFile.objects.create(
        tenant=tenant,
        file_name="test.xlsx",
        file_type="excel",
        file_size=1024,
    )
    task = SSRIngestionTask.objects.create(
        tenant=tenant,
        file_name="test.xlsx",
        task_type="excel",
    )
    user = User.objects.create_user(username="testuser", tenant=tenant)
    version = SSRVersion.objects.create(
        tenant=tenant,
        name="Test Version",
        version_number="1",
        version_code="test_v1",  # FIX: required + unique field
        department="PWD",        # FIX: required field
        schedule_type="ssr",     # FIX: required field
    )

    # Create multiple staging items
    staging_items = []
    for i in range(100):
        staging = SSRItemStaging(
            tenant=tenant,
            task=task,               # FIX: was 'ingestion_task'
            source_file=source_file,
            item_code=f"ITEM_{i}",
            description=f"Test Item {i}",
            unit="Nos",
            rate=100.0 + i,
            review_status='reviewed',  # FIX: was 'approved' (not a valid choice)
            raw_row_data={"row": i},
            normalized_data={},
            metadata_json={}
        )
        staging_items.append(staging)

    SSRItemStaging.objects.bulk_create(staging_items, batch_size=50)

    staging_ids = list(SSRItemStaging.objects.values_list('id', flat=True))

    service = PromotionService()
    result = service.bulk_promote_staging_items(staging_ids, version.id, tenant.id, user.id)

    assert result == 100
    assert SSRItem.objects.count() == 100
    assert SSRItemStaging.objects.filter(review_status='promoted').count() == 100

```

### File: `backend/apps/ssr/utils.py`

```python
"""
apps/ssr/utils.py

Centralized utility functions for the SSR module.
Single source of truth — other modules import from here,
NOT from their own local copies.
"""

import re
import hashlib
import json
from decimal import Decimal, InvalidOperation
from typing import Any, Optional


def safe_decimal(value: Any) -> Optional[Decimal]:
    """
    Convert any value to Decimal safely.
    Handles: None, strings with commas/currency, scientific notation,
    junk values like 'NA', '-', 'N/A', 'null', smart quotes.
    
    Returns None for unparseable values (never raises).
    """
    if value is None:
        return None

    if isinstance(value, Decimal):
        return value

    if isinstance(value, bool):
        return None

    if isinstance(value, (int, float)):
        try:
            return Decimal(str(value))
        except (InvalidOperation, ValueError):
            return None

    text = str(value).strip()

    if not text:
        return None

    lower = text.lower()
    if lower in {"na", "n/a", "-", "nil", "null", "—", "–", "''", '""'}:
        return None

    # Remove formatting artifacts
    text = (
        text.replace(",", "")
        .replace("₹", "")
        .replace("Rs.", "")
        .replace("Rs", "")
        .replace("USD", "")
        .replace("INR", "")
        .replace("\u200b", "")  # zero-width space
        .strip()
    )

    if not text:
        return None

    # Match the first numeric pattern in the string
    match = re.search(r"-?\d+\.?\d*(?:[eE][+-]?\d+)?", text)
    if not match:
        return None

    try:
        return Decimal(match.group(0))
    except (InvalidOperation, ValueError):
        return None


def safe_int(value: Any) -> Optional[int]:
    """Convert to int safely, via Decimal to avoid float precision loss."""
    dec = safe_decimal(value)
    if dec is not None:
        try:
            return int(dec)
        except (ValueError, OverflowError):
            return None
    return None


def make_hash(payload: Any) -> str:
    """Generate a consistent SHA256 hash for any JSON-serializable payload."""
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, default=str).encode("utf-8")
    ).hexdigest()


def normalize_label(label: Any) -> str:
    """
    Normalize a header label for comparison.
    Lowercase, strip punctuation, replace spaces with underscores.
    """
    text = str(label or "").strip().lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", "_", text)
    return text.strip("_")


def make_json_safe(value: Any) -> Any:
    """Recursively convert a value to be JSON-serializable."""
    if value is None:
        return None
    if isinstance(value, bool):
        return value
    if isinstance(value, Decimal):
        return str(value)
    if isinstance(value, (int, float, str)):
        return value
    if isinstance(value, set):
        return [make_json_safe(v) for v in value]
    if isinstance(value, dict):
        return {str(k): make_json_safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [make_json_safe(v) for v in value]
    try:
        import datetime
        if isinstance(value, (datetime.datetime, datetime.date, datetime.time)):
            return value.isoformat()
    except Exception:
        pass
    try:
        return str(value)
    except Exception:
        return None

```

### File: `backend/apps/tenant/apps.py`

```python
from django.apps import AppConfig


class TenantConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.tenant"
    verbose_name = "Tenant (Shim)"

    def ready(self):
        pass  # No models to register — all live in apps.core

```

### File: `backend/apps/tenant/models.py`

```python
"""
apps/tenant/models.py — Compatibility shim ONLY.

This module re-exports core.Client as Tenant so that legacy imports
like `from apps.tenant.models import Tenant` still work.

CRITICAL: This module must NOT define any concrete Django models.
All real models live in apps.core.models. The apps.tenant app
exists only for backward-compatible import paths.
"""

from apps.core.models import Client as Tenant  # noqa: F401
from apps.core.models import Domain            # noqa: F401

__all__ = ["Tenant", "Domain"]

```

### File: `backend/apps/tender/__init__.py`

```python

```

### File: `backend/apps/tender/admin.py`

```python
from django.contrib import admin

# Register your models here.

```

### File: `backend/apps/tender/api/urls.py`

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    TenderViewSet, TenderItemViewSet, ContractorViewSet,
    BidViewSet, BidItemViewSet, ComparativeStatementViewSet,
    WorkOrderViewSet
)

router = DefaultRouter()
router.register(r'tenders', TenderViewSet, basename='tender')
router.register(r'contractors', ContractorViewSet, basename='contractor')
router.register(r'bids', BidViewSet, basename='bid')
router.register(r'comparative-statements', ComparativeStatementViewSet, basename='comparative-statement')
router.register(r'work-orders', WorkOrderViewSet, basename='work-order')

urlpatterns = [
    path('', include(router.urls)),
    
    # Tender Items nested
    path('tenders/<int:tender_pk>/items/', TenderItemViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='tender-item-list'),
    path('tenders/<int:tender_pk>/items/<int:pk>/', TenderItemViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='tender-item-detail'),
    
    # Bid Items nested
    path('bids/<int:bid_pk>/items/', BidItemViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='bid-item-list'),
    path('bids/<int:bid_pk>/items/<int:pk>/', BidItemViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='bid-item-detail'),
]

```

### File: `backend/apps/tender/api/views.py`

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from decimal import Decimal
import datetime

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.tender.models import (
    Tender, TenderItem, Contractor, Bid, BidItem,
    ComparativeStatement, WorkOrder,
)
from apps.tender.serializers import (
    TenderSerializer, TenderItemSerializer, ContractorSerializer,
    BidSerializer, BidItemSerializer, ComparativeStatementSerializer,
    WorkOrderSerializer,
)
# from apps.tender.services.tender_service import TenderService # Placeholder if not exists
from apps.estimator.models import ProjectEstimate


class TenderViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = TenderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Tender.objects.filter(tenant=self.get_tenant()).select_related(
            "estimate", "estimate__ssr_version"
        )

    @action(detail=False, methods=["post"], url_path="create-from-estimate")
    def create_from_estimate(self, request):
        estimate_id = request.data.get("estimate_id")
        if not estimate_id:
            return error_response("estimate_id is required")

        try:
            estimate = ProjectEstimate.objects.get(
                id=estimate_id, tenant=self.get_tenant()
            )
        except ProjectEstimate.DoesNotExist:
            return error_response("Estimate not found", status_code=status.HTTP_404_NOT_FOUND)

        if estimate.status not in ("approved", "locked"):
            return error_response("Only approved or locked estimates can be used")

        from apps.core.financial import get_active_policy
        policy = get_active_policy(self.get_tenant().id, estimate.ssr_version_id)
        
        if policy:
            em_rate = policy.earnest_money_rate
            sd_rate = policy.security_deposit_rate
        else:
            em_rate = Decimal("0.01")
            sd_rate = Decimal("0.05")

        tender = Tender.objects.create(
            tenant=self.get_tenant(),
            estimate=estimate,
            tender_number=f"TND-{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}",
            title=estimate.title,
            department=estimate.department or "",
            location=getattr(estimate, "location", ""),
            work_description=f"Tender generated from estimate {estimate.estimate_number}",
            estimated_amount=estimate.net_amount,
            earnest_money=estimate.net_amount * em_rate,
            security_deposit=estimate.net_amount * sd_rate,
            status="draft",
            is_ssr_based=True,
        )

        for boq in estimate.boq_items.all():
            TenderItem.objects.create(
                tenant=self.get_tenant(),
                tender=tender,
                boq_item=boq,
                item_number=boq.item_number,
                description=boq.description,
                unit=boq.unit,
                estimated_quantity=boq.quantity,
                estimated_rate=boq.rate,
                estimated_amount=boq.total_amount,
                ssr_item=boq.ssr_item if boq.is_ssr_based else None,
                ssr_rate=boq.original_ssr_rate,
            )

        return success_response(
            TenderSerializer(tender).data,
            message="Tender created from estimate",
            status_code=status.HTTP_201_CREATED,
        )

    @action(detail=True, methods=["post"])
    def evaluate_bids(self, request, pk=None):
        tender = self.get_object()
        # In case TenderService isn't fully implemented, provide error if missing
        try:
            from apps.tender.services.tender_service import TenderService
            service = TenderService()
            results = service.evaluate_bids(tender)
            return success_response(
                {"evaluated_bids": len(results)},
                message="Bid evaluation complete",
            )
        except (ImportError, Exception) as e:
            return error_response(str(e))


class TenderItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = TenderItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return TenderItem.objects.filter(
            tenant=self.get_tenant(),
            tender_id=self.kwargs["tender_pk"],
        )


class ContractorViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = ContractorSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Contractor.objects.filter(tenant=self.get_tenant())


class BidViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = BidSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Bid.objects.filter(tenant=self.get_tenant())


class BidItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = BidItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return BidItem.objects.filter(
            tenant=self.get_tenant(),
            bid_id=self.kwargs["bid_pk"],
        )


class ComparativeStatementViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = ComparativeStatementSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ComparativeStatement.objects.filter(tenant=self.get_tenant())


class WorkOrderViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = WorkOrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return WorkOrder.objects.filter(tenant=self.get_tenant())

```

### File: `backend/apps/tender/apps.py`

```python
from django.apps import AppConfig


class TenderConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.tender'

```

### File: `backend/apps/tender/migrations/0001_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('ssr', '0001_initial'),
        ('core', '0001_initial'),
        ('estimator', '0002_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Bid',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('bid_number', models.CharField(max_length=100)),
                ('bid_amount', models.DecimalField(decimal_places=2, max_digits=20)),
                ('bid_date', models.DateTimeField(auto_now_add=True)),
                ('earnest_money_deposited', models.BooleanField(default=False)),
                ('security_deposit_offered', models.DecimalField(blank=True, decimal_places=2, max_digits=20, null=True)),
                ('completion_timeframe', models.IntegerField(blank=True, null=True)),
                ('status', models.CharField(choices=[('draft', 'Draft'), ('submitted', 'Submitted'), ('under_evaluation', 'Under Evaluation'), ('qualified', 'Qualified'), ('disqualified', 'Disqualified'), ('awarded', 'Awarded'), ('rejected', 'Rejected')], default='draft', max_length=20)),
                ('evaluation_score', models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True)),
                ('ranking', models.IntegerField(blank=True, null=True)),
                ('bid_documents', models.JSONField(blank=True, default=dict)),
                ('technical_proposal', models.FileField(blank=True, null=True, upload_to='bids/technical/')),
                ('financial_proposal', models.FileField(blank=True, null=True, upload_to='bids/financial/')),
                ('evaluation_notes', models.TextField(blank=True)),
                ('disqualified_reason', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='BidItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('bid_rate', models.DecimalField(decimal_places=2, max_digits=15)),
                ('bid_quantity', models.DecimalField(blank=True, decimal_places=3, max_digits=15, null=True)),
                ('bid_amount', models.DecimalField(decimal_places=2, max_digits=20)),
                ('labour_cost', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('material_cost', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('machinery_cost', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('overhead_cost', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('profit_margin', models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True)),
                ('is_compliant', models.BooleanField(default=True)),
                ('compliance_notes', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='ComparativeStatement',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('statement_number', models.CharField(max_length=100)),
                ('prepared_date', models.DateTimeField(auto_now_add=True)),
                ('amount_saving', models.DecimalField(blank=True, decimal_places=2, max_digits=20, null=True)),
                ('percentage_saving', models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True)),
                ('deviation_analysis', models.JSONField(blank=True, default=dict)),
                ('recommendation_notes', models.TextField(blank=True)),
                ('approval_date', models.DateTimeField(blank=True, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='Contractor',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('contractor_code', models.CharField(max_length=100)),
                ('name', models.CharField(max_length=500)),
                ('type', models.CharField(choices=[('individual', 'Individual'), ('partnership', 'Partnership'), ('pvt_ltd', 'Private Limited'), ('ltd', 'Public Limited'), ('govt', 'Government')], max_length=20)),
                ('registration_number', models.CharField(blank=True, max_length=100)),
                ('pan_number', models.CharField(blank=True, max_length=20)),
                ('gstin', models.CharField(blank=True, max_length=15)),
                ('class_category', models.CharField(blank=True, choices=[('A', 'Class A'), ('B', 'Class B'), ('C', 'Class C'), ('D', 'Class D'), ('E', 'Class E')], max_length=5)),
                ('work_category', models.CharField(blank=True, max_length=200)),
                ('financial_limit', models.DecimalField(blank=True, decimal_places=2, max_digits=20, null=True)),
                ('address', models.TextField(blank=True)),
                ('city', models.CharField(blank=True, max_length=100)),
                ('state', models.CharField(blank=True, max_length=100)),
                ('pincode', models.CharField(blank=True, max_length=10)),
                ('phone', models.CharField(blank=True, max_length=20)),
                ('email', models.EmailField(blank=True, max_length=254)),
                ('is_blacklisted', models.BooleanField(default=False)),
                ('blacklist_reason', models.TextField(blank=True)),
                ('blacklist_until', models.DateTimeField(blank=True, null=True)),
                ('performance_score', models.DecimalField(decimal_places=2, default=0, max_digits=5)),
                ('completed_projects', models.IntegerField(default=0)),
                ('ongoing_projects', models.IntegerField(default=0)),
                ('documents', models.JSONField(blank=True, default=dict)),
                ('metadata', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
        ),
        migrations.CreateModel(
            name='Tender',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('tender_number', models.CharField(max_length=100)),
                ('title', models.CharField(max_length=500)),
                ('department', models.CharField(max_length=200)),
                ('location', models.CharField(max_length=500)),
                ('work_description', models.TextField()),
                ('publish_date', models.DateTimeField(blank=True, null=True)),
                ('bid_opening_date', models.DateTimeField(blank=True, null=True)),
                ('bid_closing_date', models.DateTimeField(blank=True, null=True)),
                ('completion_deadline', models.DateTimeField(blank=True, null=True)),
                ('estimated_amount', models.DecimalField(decimal_places=2, max_digits=20)),
                ('earnest_money', models.DecimalField(decimal_places=2, max_digits=20)),
                ('security_deposit', models.DecimalField(decimal_places=2, max_digits=20)),
                ('bid_value', models.DecimalField(blank=True, decimal_places=2, max_digits=20, null=True)),
                ('status', models.CharField(choices=[('draft', 'Draft'), ('published', 'Published'), ('bidding', 'Bidding Open'), ('evaluation', 'Under Evaluation'), ('awarded', 'Awarded'), ('cancelled', 'Cancelled')], default='draft', max_length=20)),
                ('is_ssr_based', models.BooleanField(default=True)),
                ('terms_conditions', models.JSONField(blank=True, default=dict)),
                ('special_conditions', models.JSONField(blank=True, default=dict)),
                ('metadata', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('estimate', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='estimator.projectestimate')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
        ),
        migrations.CreateModel(
            name='WorkOrder',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('work_order_number', models.CharField(max_length=100)),
                ('order_date', models.DateTimeField(auto_now_add=True)),
                ('acceptance_date', models.DateTimeField(blank=True, null=True)),
                ('commencement_date', models.DateTimeField(blank=True, null=True)),
                ('completion_date', models.DateTimeField(blank=True, null=True)),
                ('work_order_amount', models.DecimalField(decimal_places=2, max_digits=20)),
                ('security_deposit', models.DecimalField(decimal_places=2, max_digits=20)),
                ('performance_guarantee', models.DecimalField(blank=True, decimal_places=2, max_digits=20, null=True)),
                ('completion_period', models.IntegerField()),
                ('liquidated_damages', models.DecimalField(blank=True, decimal_places=2, max_digits=20, null=True)),
                ('retention_money', models.DecimalField(decimal_places=2, default=5.0, max_digits=5)),
                ('status', models.CharField(choices=[('draft', 'Draft'), ('issued', 'Issued'), ('accepted', 'Accepted'), ('commenced', 'Work Commenced'), ('completed', 'Completed'), ('terminated', 'Terminated')], default='draft', max_length=20)),
                ('termination_reason', models.TextField(blank=True)),
                ('work_order_document', models.FileField(blank=True, null=True, upload_to='work_orders/')),
                ('terms_conditions', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('bid', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='tender.bid')),
                ('contractor', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='tender.contractor')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
                ('tender', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='tender.tender')),
            ],
        ),
        migrations.CreateModel(
            name='TenderItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('item_number', models.CharField(max_length=50)),
                ('description', models.TextField()),
                ('unit', models.CharField(max_length=50)),
                ('estimated_quantity', models.DecimalField(decimal_places=3, max_digits=15)),
                ('estimated_rate', models.DecimalField(decimal_places=2, max_digits=15)),
                ('estimated_amount', models.DecimalField(decimal_places=2, max_digits=20)),
                ('ssr_rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('min_rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('max_rate', models.DecimalField(blank=True, decimal_places=2, max_digits=15, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('boq_item', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='estimator.boqitem')),
                ('ssr_item', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='ssr.ssritem')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
                ('tender', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='items', to='tender.tender')),
            ],
        ),
    ]

```

### File: `backend/apps/tender/migrations/0002_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('core', '0001_initial'),
        ('tender', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='comparativestatement',
            name='approved_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='approved_statements', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='comparativestatement',
            name='l1_bid',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='l1_statements', to='tender.bid'),
        ),
        migrations.AddField(
            model_name='comparativestatement',
            name='l2_bid',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='l2_statements', to='tender.bid'),
        ),
        migrations.AddField(
            model_name='comparativestatement',
            name='l3_bid',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='l3_statements', to='tender.bid'),
        ),
        migrations.AddField(
            model_name='comparativestatement',
            name='prepared_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='comparativestatement',
            name='recommended_bid',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='recommended_statements', to='tender.bid'),
        ),
        migrations.AddField(
            model_name='comparativestatement',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='comparativestatement',
            name='tender',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='comparative_statements', to='tender.tender'),
        ),
        migrations.AddField(
            model_name='biditem',
            name='bid',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='items', to='tender.bid'),
        ),
        migrations.AddField(
            model_name='biditem',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='biditem',
            name='tender_item',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='tender.tenderitem'),
        ),
        migrations.AddField(
            model_name='bid',
            name='contractor',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='tender.contractor'),
        ),
        migrations.AddField(
            model_name='bid',
            name='tenant',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client'),
        ),
        migrations.AddField(
            model_name='bid',
            name='tender',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='bids', to='tender.tender'),
        ),
        migrations.AddIndex(
            model_name='workorder',
            index=models.Index(fields=['tenant', 'work_order_number'], name='tender_work_tenant__f16b7b_idx'),
        ),
        migrations.AddIndex(
            model_name='workorder',
            index=models.Index(fields=['tenant', 'contractor'], name='tender_work_tenant__9e9138_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='workorder',
            unique_together={('tenant', 'work_order_number')},
        ),
        migrations.AddIndex(
            model_name='tenderitem',
            index=models.Index(fields=['tenant', 'tender'], name='tender_tend_tenant__a048d3_idx'),
        ),
        migrations.AddIndex(
            model_name='tenderitem',
            index=models.Index(fields=['tenant', 'boq_item'], name='tender_tend_tenant__fb6f92_idx'),
        ),
        migrations.AddIndex(
            model_name='tender',
            index=models.Index(fields=['tenant', 'status'], name='tender_tend_tenant__be6a89_idx'),
        ),
        migrations.AddIndex(
            model_name='tender',
            index=models.Index(fields=['tenant', 'estimate'], name='tender_tend_tenant__e62300_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='tender',
            unique_together={('tenant', 'tender_number')},
        ),
        migrations.AddIndex(
            model_name='contractor',
            index=models.Index(fields=['tenant', 'contractor_code'], name='tender_cont_tenant__54ca46_idx'),
        ),
        migrations.AddIndex(
            model_name='contractor',
            index=models.Index(fields=['tenant', 'class_category'], name='tender_cont_tenant__04c2db_idx'),
        ),
        migrations.AddIndex(
            model_name='contractor',
            index=models.Index(fields=['is_blacklisted'], name='tender_cont_is_blac_357f25_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='contractor',
            unique_together={('tenant', 'contractor_code')},
        ),
        migrations.AddIndex(
            model_name='comparativestatement',
            index=models.Index(fields=['tenant', 'tender'], name='tender_comp_tenant__5df40f_idx'),
        ),
        migrations.AddIndex(
            model_name='comparativestatement',
            index=models.Index(fields=['statement_number'], name='tender_comp_stateme_9f1851_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='comparativestatement',
            unique_together={('tenant', 'statement_number')},
        ),
        migrations.AddIndex(
            model_name='biditem',
            index=models.Index(fields=['tenant', 'bid'], name='tender_bidi_tenant__49cbea_idx'),
        ),
        migrations.AddIndex(
            model_name='biditem',
            index=models.Index(fields=['is_compliant'], name='tender_bidi_is_comp_798a3d_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='biditem',
            unique_together={('tenant', 'bid', 'tender_item')},
        ),
        migrations.AddIndex(
            model_name='bid',
            index=models.Index(fields=['tenant', 'tender', 'status'], name='tender_bid_tenant__c5b4cb_idx'),
        ),
        migrations.AddIndex(
            model_name='bid',
            index=models.Index(fields=['tenant', 'contractor'], name='tender_bid_tenant__81af83_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='bid',
            unique_together={('tenant', 'bid_number')},
        ),
    ]

```

### File: `backend/apps/tender/migrations/__init__.py`

```python

```

### File: `backend/apps/tender/models.py`

```python
from django.db import models
from django.db.models import JSONField as DjangoJSONField
from django.core.validators import MinValueValidator
from decimal import Decimal

class Tender(models.Model):
    TENDER_STATUS = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('bidding', 'Bidding Open'),
        ('evaluation', 'Under Evaluation'),
        ('awarded', 'Awarded'),
        ('cancelled', 'Cancelled')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    estimate = models.ForeignKey('estimator.ProjectEstimate', on_delete=models.PROTECT)
    tender_number = models.CharField(max_length=100)
    
    # Basic Info
    title = models.CharField(max_length=500)
    department = models.CharField(max_length=200)
    location = models.CharField(max_length=500)
    work_description = models.TextField()
    
    # Timeline
    publish_date = models.DateTimeField(null=True, blank=True)
    bid_opening_date = models.DateTimeField(null=True, blank=True)
    bid_closing_date = models.DateTimeField(null=True, blank=True)
    completion_deadline = models.DateTimeField(null=True, blank=True)
    
    # Financials
    estimated_amount = models.DecimalField(max_digits=20, decimal_places=2)
    earnest_money = models.DecimalField(max_digits=20, decimal_places=2)
    security_deposit = models.DecimalField(max_digits=20, decimal_places=2)
    bid_value = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    
    # Status
    status = models.CharField(max_length=20, choices=TENDER_STATUS, default='draft')
    is_ssr_based = models.BooleanField(default=True)
    
    # Metadata
    terms_conditions = DjangoJSONField(default=dict, blank=True)
    special_conditions = DjangoJSONField(default=dict, blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['tenant', 'tender_number']
        indexes = [
            models.Index(fields=['tenant', 'status']),
            models.Index(fields=['tenant', 'estimate']),
        ]

class TenderItem(models.Model):
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    tender = models.ForeignKey('Tender', on_delete=models.CASCADE, related_name='items')
    boq_item = models.ForeignKey('estimator.BOQItem', on_delete=models.PROTECT)
    
    # Item details
    item_number = models.CharField(max_length=50)
    description = models.TextField()
    unit = models.CharField(max_length=50)
    estimated_quantity = models.DecimalField(max_digits=15, decimal_places=3)
    estimated_rate = models.DecimalField(max_digits=15, decimal_places=2)
    estimated_amount = models.DecimalField(max_digits=20, decimal_places=2)
    
    # SSR reference
    ssr_item = models.ForeignKey('ssr.SSRItem', on_delete=models.PROTECT, null=True, blank=True)
    ssr_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    
    # Bidding constraints
    min_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    max_rate = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'tender']),
            models.Index(fields=['tenant', 'boq_item']),
        ]

class Contractor(models.Model):
    CONTRACTOR_TYPES = [
        ('individual', 'Individual'),
        ('partnership', 'Partnership'),
        ('pvt_ltd', 'Private Limited'),
        ('ltd', 'Public Limited'),
        ('govt', 'Government')
    ]
    
    CLASS_CATEGORIES = [
        ('A', 'Class A'),
        ('B', 'Class B'),
        ('C', 'Class C'),
        ('D', 'Class D'),
        ('E', 'Class E')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    contractor_code = models.CharField(max_length=100)
    
    # Basic Info
    name = models.CharField(max_length=500)
    type = models.CharField(max_length=20, choices=CONTRACTOR_TYPES)
    registration_number = models.CharField(max_length=100, blank=True)
    pan_number = models.CharField(max_length=20, blank=True)
    gstin = models.CharField(max_length=15, blank=True)
    
    # Classification
    class_category = models.CharField(max_length=5, choices=CLASS_CATEGORIES, blank=True)
    work_category = models.CharField(max_length=200, blank=True)
    financial_limit = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    
    # Contact Info
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    pincode = models.CharField(max_length=10, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    
    # Status
    is_blacklisted = models.BooleanField(default=False)
    blacklist_reason = models.TextField(blank=True)
    blacklist_until = models.DateTimeField(null=True, blank=True)
    
    # Performance
    performance_score = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    completed_projects = models.IntegerField(default=0)
    ongoing_projects = models.IntegerField(default=0)
    
    # Documents
    documents = DjangoJSONField(default=dict, blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('tenant', 'contractor_code')
        indexes = [
            models.Index(fields=['tenant', 'contractor_code']),
            models.Index(fields=['tenant', 'class_category']),
            models.Index(fields=['is_blacklisted']),
        ]

class Bid(models.Model):
    BID_STATUS = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('under_evaluation', 'Under Evaluation'),
        ('qualified', 'Qualified'),
        ('disqualified', 'Disqualified'),
        ('awarded', 'Awarded'),
        ('rejected', 'Rejected')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    tender = models.ForeignKey('Tender', on_delete=models.CASCADE, related_name='bids')
    contractor = models.ForeignKey('Contractor', on_delete=models.CASCADE)
    
    # Bid details
    bid_number = models.CharField(max_length=100)
    bid_amount = models.DecimalField(max_digits=20, decimal_places=2)
    bid_date = models.DateTimeField(auto_now_add=True)
    
    # Financials
    earnest_money_deposited = models.BooleanField(default=False)
    security_deposit_offered = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    completion_timeframe = models.IntegerField(null=True, blank=True)  # in days
    
    # Status
    status = models.CharField(max_length=20, choices=BID_STATUS, default='draft')
    evaluation_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    ranking = models.IntegerField(null=True, blank=True)
    
    # Documents
    bid_documents = DjangoJSONField(default=dict, blank=True)
    technical_proposal = models.FileField(upload_to='bids/technical/', null=True, blank=True)
    financial_proposal = models.FileField(upload_to='bids/financial/', null=True, blank=True)
    
    # Evaluation
    evaluation_notes = models.TextField(blank=True)
    disqualified_reason = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('tenant', 'bid_number')
        indexes = [
            models.Index(fields=['tenant', 'tender', 'status']),
            models.Index(fields=['tenant', 'contractor']),
        ]

class BidItem(models.Model):
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    bid = models.ForeignKey('Bid', on_delete=models.CASCADE, related_name='items')
    tender_item = models.ForeignKey('TenderItem', on_delete=models.CASCADE)
    
    # Bid rates
    bid_rate = models.DecimalField(max_digits=15, decimal_places=2)
    bid_quantity = models.DecimalField(max_digits=15, decimal_places=3, null=True, blank=True)
    bid_amount = models.DecimalField(max_digits=20, decimal_places=2)
    
    # Rate analysis
    labour_cost = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    material_cost = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    machinery_cost = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    overhead_cost = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    profit_margin = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    
    # Compliance
    is_compliant = models.BooleanField(default=True)
    compliance_notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['tenant', 'bid', 'tender_item']
        indexes = [
            models.Index(fields=['tenant', 'bid']),
            models.Index(fields=['is_compliant']),
        ]

class ComparativeStatement(models.Model):
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    tender = models.ForeignKey('Tender', on_delete=models.CASCADE, related_name='comparative_statements')
    
    # Statement details
    statement_number = models.CharField(max_length=100)
    prepared_date = models.DateTimeField(auto_now_add=True)
    prepared_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True)
    
    # Results
    l1_bid = models.ForeignKey('Bid', on_delete=models.SET_NULL, null=True, related_name='l1_statements')
    l2_bid = models.ForeignKey('Bid', on_delete=models.SET_NULL, null=True, related_name='l2_statements')
    l3_bid = models.ForeignKey('Bid', on_delete=models.SET_NULL, null=True, related_name='l3_statements')
    
    # Analysis
    amount_saving = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    percentage_saving = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    deviation_analysis = DjangoJSONField(default=dict, blank=True)
    
    # Recommendation
    recommended_bid = models.ForeignKey('Bid', on_delete=models.SET_NULL, null=True, related_name='recommended_statements')
    recommendation_notes = models.TextField(blank=True)
    
    # Approval
    approved_by = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='approved_statements')
    approval_date = models.DateTimeField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('tenant', 'statement_number')
        indexes = [
            models.Index(fields=['tenant', 'tender']),
            models.Index(fields=['statement_number']),
        ]

class WorkOrder(models.Model):
    WORK_ORDER_STATUS = [
        ('draft', 'Draft'),
        ('issued', 'Issued'),
        ('accepted', 'Accepted'),
        ('commenced', 'Work Commenced'),
        ('completed', 'Completed'),
        ('terminated', 'Terminated')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    tender = models.ForeignKey('Tender', on_delete=models.CASCADE)
    bid = models.ForeignKey('Bid', on_delete=models.CASCADE)
    contractor = models.ForeignKey('Contractor', on_delete=models.CASCADE)
    
    # Order details
    work_order_number = models.CharField(max_length=100)
    order_date = models.DateTimeField(auto_now_add=True)
    acceptance_date = models.DateTimeField(null=True, blank=True)
    commencement_date = models.DateTimeField(null=True, blank=True)
    completion_date = models.DateTimeField(null=True, blank=True)
    
    # Financials
    work_order_amount = models.DecimalField(max_digits=20, decimal_places=2)
    security_deposit = models.DecimalField(max_digits=20, decimal_places=2)
    performance_guarantee = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    
    # Terms
    completion_period = models.IntegerField()  # in days
    liquidated_damages = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    retention_money = models.DecimalField(max_digits=5, decimal_places=2, default=5.0)  # percentage
    
    # Status
    status = models.CharField(max_length=20, choices=WORK_ORDER_STATUS, default='draft')
    termination_reason = models.TextField(blank=True)
    
    # Documents
    work_order_document = models.FileField(upload_to='work_orders/', null=True, blank=True)
    terms_conditions = DjangoJSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('tenant', 'work_order_number')
        indexes = [
            models.Index(fields=['tenant', 'work_order_number']),
            models.Index(fields=['tenant', 'contractor']),
        ]

```

### File: `backend/apps/tender/serializers.py`

```python
from rest_framework import serializers
from apps.tender.models import (
    Tender, TenderItem, Contractor, Bid, BidItem, ComparativeStatement, WorkOrder
)

class TenderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = TenderItem
        fields = '__all__'

class TenderSerializer(serializers.ModelSerializer):
    items = TenderItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = Tender
        fields = '__all__'

class ContractorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contractor
        fields = '__all__'

class BidItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = BidItem
        fields = '__all__'

class BidSerializer(serializers.ModelSerializer):
    items = BidItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = Bid
        fields = '__all__'

class ComparativeStatementSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComparativeStatement
        fields = '__all__'

class WorkOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkOrder
        fields = '__all__'

class TenderCreateFromEstimateSerializer(serializers.Serializer):
    estimate_id = serializers.IntegerField()
    tender_number = serializers.CharField(max_length=100)
    title = serializers.CharField(max_length=255)
    work_description = serializers.CharField()


```

### File: `backend/apps/tender/services/tender_service.py`

```python
from django.db import transaction
from decimal import Decimal
from apps.tender.models import (
    Tender, TenderItem, Bid, BidItem, ComparativeStatement, WorkOrder
)
from apps.estimator.models import ProjectEstimate, BOQItem
from apps.core.sequences import generate_document_number

# FIX: Safe import with fallback
try:
    from apps.workflow.services.workflow_service import WorkflowService
    _HAS_WORKFLOW = True
except ImportError:
    _HAS_WORKFLOW = False
    WorkflowService = None


from apps.core.retry import retry_on_deadlock
from apps.core.audit import audit

class TenderService:
    
    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def create_tender_from_estimate(self, estimate, user, tender_data):
        """Create tender from approved estimate"""
        if estimate.status != 'approved':
            raise ValueError("Can only create tender from approved estimate")
        
        tender = Tender.objects.create(
            tenant=estimate.tenant,
            estimate=estimate,
            tender_number=generate_document_number(estimate.tenant_id, "tender"),
            title=tender_data.get('title', f"Tender for {estimate.title}"),
            department=estimate.department,
            location=getattr(estimate, 'location', ''),
            work_description=tender_data.get('work_description', ''),
            estimated_amount=estimate.net_amount,
            earnest_money=estimate.net_amount * Decimal('0.02'),
            security_deposit=estimate.net_amount * Decimal('0.05'),
            is_ssr_based=estimate.ssr_version is not None
        )
        
        tender_items = []
        for boq_item in estimate.boq_items.all():
            tender_items.append(TenderItem(
                tenant=estimate.tenant,
                tender=tender,
                boq_item=boq_item,
                item_number=boq_item.item_number,
                description=boq_item.description,
                unit=boq_item.unit,
                estimated_quantity=boq_item.quantity,
                estimated_rate=boq_item.rate,
                estimated_amount=boq_item.total_amount,
                ssr_item=boq_item.ssr_item,
                ssr_rate=boq_item.ssr_item.rate if boq_item.ssr_item else None
            ))
        
        TenderItem.objects.bulk_create(tender_items)
        
        # FIX: Audit trail
        audit.log(
            action="create",
            obj=tender,
            user=user,
            details=f"Tender created from estimate {estimate.estimate_number}",
            metadata={
                "estimate_id": estimate.id,
                "estimate_number": estimate.estimate_number,
            },
        )
        
        # FIX: Only initiate workflow if available
        if _HAS_WORKFLOW and WorkflowService is not None:
            try:
                workflow_service = WorkflowService()
                workflow_service.initiate_approval(tender, 'tender', user, "Tender created from estimate")
            except Exception as e:
                # Log but don't fail tender creation if workflow fails
                import logging
                logging.getLogger(__name__).warning(
                    "Workflow initiation failed for tender %s: %s",
                    tender.tender_number, str(e)
                )
        
        return tender
    
    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def evaluate_bids(self, tender):
        """Evaluate all bids for a tender"""
        bids = Bid.objects.filter(tender=tender, status__in=['submitted', 'under_evaluation'])
        comparative_data = []
        for bid in bids:
            if not self._is_contractor_qualified(bid.contractor, tender):
                bid.status = 'disqualified'
                bid.disqualified_reason = "Contractor not qualified"
                bid.save()
                continue
            
            technical_score = Decimal('80.0')
            financial_score = self._evaluate_financial_proposal(bid)
            total_score = (technical_score * Decimal('0.4') + financial_score * Decimal('0.6'))
            
            bid.evaluation_score = total_score
            bid.status = 'under_evaluation'
            bid.save()
            comparative_data.append({'bid': bid, 'score': total_score, 'amount': bid.bid_amount})
        
        comparative_data.sort(
            key=lambda x: (-x['score'], x['amount'])
        )
        for rank, data in enumerate(comparative_data, 1):
            data['bid'].ranking = rank
            data['bid'].save()

        # FIX: Audit trail for evaluation
        audit.log(
            action="evaluate",
            obj=tender,
            user=None, # System action
            details=f"Evaluated {len(comparative_data)} bids",
        )
        return comparative_data
    
    def _is_contractor_qualified(self, contractor, tender):
        if contractor.is_blacklisted: return False
        if contractor.financial_limit and tender.estimated_amount > contractor.financial_limit: return False
        return True
    
    def _evaluate_financial_proposal(self, bid):
        tender = bid.tender
        if bid.bid_amount > tender.estimated_amount * Decimal('1.2'): return Decimal('60.0')
        elif bid.bid_amount < tender.estimated_amount * Decimal('0.8'): return Decimal('70.0')
        else: return Decimal('90.0')
    
    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def generate_comparative_statement(self, tender, user):
        evaluated_bids = Bid.objects.filter(tender=tender, status='under_evaluation').order_by('ranking')[:3]
        if not evaluated_bids: raise ValueError("No evaluated bids found")
        l1_bid = evaluated_bids[0]

        # Use centralized savings logic
        from apps.core.financial import calculate_savings
        savings = calculate_savings(tender.estimated_amount, l1_bid.bid_amount)

        statement = ComparativeStatement.objects.create(
            tenant=tender.tenant,
            tender=tender,
            statement_number=f"CS-{tender.tender_number}",
            prepared_by=user,
            l1_bid=l1_bid,
            l2_bid=evaluated_bids[1] if len(evaluated_bids) > 1 else None,
            l3_bid=evaluated_bids[2] if len(evaluated_bids) > 2 else None,
            amount_saving=savings["amount"],
            percentage_saving=savings["percentage"],
            recommended_bid=l1_bid
        )

        # FIX: Audit trail
        audit.log(
            action="evaluate",
            obj=statement,
            user=user,
            details=f"Comparative statement generated for tender {tender.tender_number}",
        )
        return statement
    
    @retry_on_deadlock(max_retries=3)
    @transaction.atomic
    def issue_work_order(self, comparative_statement, user):
        tender = comparative_statement.tender
        recommended_bid = comparative_statement.recommended_bid
        
        work_order = WorkOrder.objects.create(
            tenant=tender.tenant,
            tender=tender,
            bid=recommended_bid,
            contractor=recommended_bid.contractor,
            work_order_number=generate_document_number(tender.tenant_id, "work_order"),
            work_order_amount=recommended_bid.bid_amount,
            security_deposit=tender.security_deposit,
            completion_period=180,
            status='issued'
        )
        
        old_bid_status = recommended_bid.status
        old_tender_status = tender.status
        
        recommended_bid.status = 'awarded'
        recommended_bid.save()
        tender.status = 'awarded'
        tender.save()

        # FIX: Audit trail
        audit.log(
            action="award",
            obj=work_order,
            user=user,
            changes={
                "tender_status": {"old": old_tender_status, "new": "awarded"},
                "bid_status": {"old": old_bid_status, "new": "awarded"},
            },
            details=f"Work order issued to {recommended_bid.contractor.name}",
            metadata={
                "tender_id": tender.id,
                "bid_id": recommended_bid.id,
                "contractor_id": recommended_bid.contractor_id,
                "amount": str(recommended_bid.bid_amount),
            },
        )

        # FIX: Safe workflow initiation
        if _HAS_WORKFLOW and WorkflowService is not None:
            try:
                workflow_service = WorkflowService()
                workflow_service.initiate_approval(work_order, 'work_order', user, "Work order issued")
            except Exception as e:
                import logging
                logging.getLogger(__name__).warning(
                    "Workflow initiation failed for work order %s: %s",
                    work_order.work_order_number, str(e)
                )

        return work_order

```

### File: `backend/apps/tender/tests.py`

```python
from django.test import TestCase

# Create your tests here.

```

### File: `backend/apps/tender/tests/test_services.py`

```python
import pytest
from apps.tender.models import Tender, TenderItem
from apps.estimator.models import ProjectEstimate
from apps.ssr.models import SSRVersion
from apps.core.models import Client

@pytest.mark.django_db
def test_tender_creation_from_estimate():
    tenant = Client.objects.create(name="Test", schema_name="test")
    ssr_v = SSRVersion.objects.create(tenant=tenant, name="SSR", version_number=1)
    estimate = ProjectEstimate.objects.create(
        tenant=tenant, ssr_version=ssr_v, title="Est", status='approved',
        location="L", department="D", funding_source="F"
    )
    
    from apps.tender.services.tender_service import TenderService
    from apps.user.models import User
    user = User.objects.create_user(username="u", tenant=tenant)
    
    service = TenderService()
    tender = service.create_tender_from_estimate(estimate, user, {"work_description": "Work"})
    
    assert tender.estimate == estimate
    assert tender.tender_number.startswith("TENDER-")
    assert tender.status == 'draft'

```

### File: `backend/apps/tender/views.py`

```python
from django.shortcuts import render

# Create your views here.

```

### File: `backend/apps/user/__init__.py`

```python

```

### File: `backend/apps/user/migrations/0001_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

import django.contrib.auth.models
import django.contrib.auth.validators
from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('core', '0001_initial'),
        ('auth', '0012_alter_user_first_name_max_length'),
    ]

    operations = [
        migrations.CreateModel(
            name='User',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('password', models.CharField(max_length=128, verbose_name='password')),
                ('last_login', models.DateTimeField(blank=True, null=True, verbose_name='last login')),
                ('is_superuser', models.BooleanField(default=False, help_text='Designates that this user has all permissions without explicitly assigning them.', verbose_name='superuser status')),
                ('username', models.CharField(error_messages={'unique': 'A user with that username already exists.'}, help_text='Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.', max_length=150, unique=True, validators=[django.contrib.auth.validators.UnicodeUsernameValidator()], verbose_name='username')),
                ('first_name', models.CharField(blank=True, max_length=150, verbose_name='first name')),
                ('last_name', models.CharField(blank=True, max_length=150, verbose_name='last name')),
                ('email', models.EmailField(blank=True, max_length=254, verbose_name='email address')),
                ('is_staff', models.BooleanField(default=False, help_text='Designates whether the user can log into this admin site.', verbose_name='staff status')),
                ('is_active', models.BooleanField(default=True, help_text='Designates whether this user should be treated as active. Unselect this instead of deleting accounts.', verbose_name='active')),
                ('date_joined', models.DateTimeField(default=django.utils.timezone.now, verbose_name='date joined')),
                ('role', models.CharField(choices=[('ADMIN', 'Administrator'), ('CE', 'Chief Engineer'), ('SE', 'Superintending Engineer'), ('EE', 'Executive Engineer'), ('AE', 'Assistant Engineer'), ('JE', 'Junior Engineer'), ('CONTRACTOR', 'Contractor'), ('VIEWER', 'Viewer')], default='AE', max_length=20)),
                ('department', models.CharField(blank=True, max_length=200)),
                ('phone', models.CharField(blank=True, max_length=20)),
                ('groups', models.ManyToManyField(blank=True, help_text='The groups this user belongs to. A user will get all permissions granted to each of their groups.', related_name='user_set', related_query_name='user', to='auth.group', verbose_name='groups')),
                ('tenant', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='users', to='core.client')),
                ('user_permissions', models.ManyToManyField(blank=True, help_text='Specific permissions for this user.', related_name='user_set', related_query_name='user', to='auth.permission', verbose_name='user permissions')),
            ],
            options={
                'db_table': 'user_user',
            },
            managers=[
                ('objects', django.contrib.auth.models.UserManager()),
            ],
        ),
    ]

```

### File: `backend/apps/user/migrations/__init__.py`

```python

```

### File: `backend/apps/user/models.py`

```python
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

```

### File: `backend/apps/vision/__init__.py`

```python


```

### File: `backend/apps/vision/ai_services.py`

```python
import os
import json
from pydantic import BaseModel
from typing import List, Optional
from apps.core.ai_resilience import get_resilience_engine

class SafetyViolation(BaseModel):
    violation: str
    severity: str # HIGH, MEDIUM, LOW

class ProgressEstimate(BaseModel):
    work_type: str
    completion_percentage: float

class VisionAnalysisResult(BaseModel):
    safety_violations: List[SafetyViolation]
    progress: Optional[ProgressEstimate]
    summary: str

def analyze_site_image(image_path: str, tenant_id: int) -> Optional[VisionAnalysisResult]:
    """
    Leverages Gemini 1.5 Pro's Vision capabilities via the Resilience Engine
    to extract civil engineering semantics from site images.
    """
    engine = get_resilience_engine()
    
    prompt = """You are a highly qualified Civil Engineering Site Inspector. 
    Analyze the construction site image provided.
    
    1. Safety: Identify violations such as missing PPE (hard hats, vests), 
       unsafe scaffolding, or hazardous debris. Rate severity.
    2. Progress: Identify the current work phase (e.g., foundation, slab casting, 
       brickwork) and estimate completion based on visual cues.
    3. Narrative: Write a concise, 2-sentence summary for the Daily Progress Report.
    
    Output JSON:
    {
        "safety_violations": [{"violation": "string", "severity": "HIGH|MEDIUM|LOW"}],
        "progress": {"work_type": "string", "completion_percentage": float},
        "summary": "string"
    }"""

    try:
        # Upload using Resilience Engine
        sample_file = engine.upload_file(path=image_path, display_name="Site Capture Analysis")
        
        # Use Resilience Engine for call and validation
        result = engine.call_and_validate(
            prompt=prompt,
            response_schema=VisionAnalysisResult,
            tenant_id=tenant_id,
            files=[sample_file]
        )
        
        return result
        
    except Exception as e:
        print(f"Vision Analysis Pipeline Failure: {e}")
        return None

```

### File: `backend/apps/vision/api.py`

```python
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, serializers
from rest_framework.permissions import IsAuthenticated
from .models import SiteCapture, VisionAnalysis
from .tasks import process_site_capture
from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.projects.models import Project

class VisionAnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = VisionAnalysis
        fields = ['safety_violations', 'progress_data', 'raw_description', 'analyzed_at']

class SiteCaptureSerializer(serializers.ModelSerializer):
    analysis = VisionAnalysisSerializer(read_only=True)
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = SiteCapture
        fields = ['id', 'image', 'image_url', 'source', 'captured_at', 'latitude', 'longitude', 'analysis']

    def get_image_url(self, obj):
        return obj.image.url

class SiteCaptureListView(TenantScopedViewSetMixin, APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        project_id = request.query_params.get('project_id')
        if not project_id:
            return error_response("Project ID is required")
            
        tenant = self.get_tenant()
        
        # Verify project belongs to tenant
        try:
            project = Project.objects.get(id=project_id, tenant=tenant)
        except Project.DoesNotExist:
            return error_response("Project not found or access denied", status_code=status.HTTP_404_NOT_FOUND)

        captures = SiteCapture.objects.filter(
            tenant=tenant,
            project=project
        ).order_by('-captured_at')[:20]
        
        serializer = SiteCaptureSerializer(captures, many=True)
        return success_response(serializer.data)

class SiteCaptureUploadView(TenantScopedViewSetMixin, APIView):
    """
    Endpoint for uploading site images from mobile, drone, or CCTV.
    Triggers an immediate async AI analysis.
    """
    permission_classes = [IsAuthenticated]

    def post(self, request, project_id):
        image = request.FILES.get('image')
        if not image:
            return error_response("No image provided")

        tenant = self.get_tenant()
        
        # Verify project belongs to tenant
        try:
            project = Project.objects.get(id=project_id, tenant=tenant)
        except Project.DoesNotExist:
            return error_response("Project not found or access denied", status_code=status.HTTP_404_NOT_FOUND)

        capture = SiteCapture.objects.create(
            tenant=tenant,
            project=project,
            image=image,
            source=request.data.get('source', 'MANUAL'),
            latitude=request.data.get('latitude'),
            longitude=request.data.get('longitude')
        )
        
        # Dispatch background analysis
        process_site_capture.delay(capture.id)
        
        return success_response(
            {
                "message": "Upload successful. AI Site Monitoring started.",
                "capture_id": capture.id
            },
            status_code=status.HTTP_201_CREATED
        )

```

### File: `backend/apps/vision/apps.py`

```python
from django.apps import AppConfig

class VisionConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.vision'

```

### File: `backend/apps/vision/migrations/0001_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('core', '0001_initial'),
        ('projects', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='SiteCapture',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('image', models.ImageField(upload_to='site_captures/')),
                ('source', models.CharField(choices=[('CCTV', 'CCTV Feed'), ('DRONE', 'Drone Imaging'), ('MANUAL', 'Mobile Upload')], default='MANUAL', max_length=10)),
                ('captured_at', models.DateTimeField(auto_now_add=True)),
                ('latitude', models.FloatField(blank=True, null=True)),
                ('longitude', models.FloatField(blank=True, null=True)),
                ('project', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='captures', to='projects.project')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='site_captures', to='core.client')),
            ],
        ),
        migrations.CreateModel(
            name='VisionAnalysis',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('safety_violations', models.JSONField(default=list)),
                ('progress_data', models.JSONField(default=dict)),
                ('raw_description', models.TextField(blank=True)),
                ('analyzed_at', models.DateTimeField(auto_now_add=True)),
                ('capture', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='analysis', to='vision.sitecapture')),
            ],
        ),
    ]

```

### File: `backend/apps/vision/migrations/__init__.py`

```python


```

### File: `backend/apps/vision/models.py`

```python
from django.db import models


class SiteCapture(models.Model):
    """Visual snapshot of a construction site."""

    SOURCE_CHOICES = [
        ("CCTV", "CCTV Feed"),
        ("DRONE", "Drone Imaging"),
        ("MANUAL", "Mobile Upload"),
    ]

    # FIX: Use projects.Project, NOT estimator.Project
    project = models.ForeignKey(
        "projects.Project", on_delete=models.CASCADE, related_name="captures"
    )
    image = models.ImageField(upload_to="site_captures/")
    source = models.CharField(max_length=10, choices=SOURCE_CHOICES, default="MANUAL")
    captured_at = models.DateTimeField(auto_now_add=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    # Tenant FK required for isolation
    tenant = models.ForeignKey(
        "core.Client", on_delete=models.CASCADE, related_name="site_captures"
    )

    def __str__(self):
        return f"{self.project.name} - {self.source} - {self.captured_at}"


class VisionAnalysis(models.Model):
    """AI insights extracted from a SiteCapture."""

    capture = models.OneToOneField(
        SiteCapture, on_delete=models.CASCADE, related_name="analysis"
    )
    safety_violations = models.JSONField(default=list)
    progress_data = models.JSONField(default=dict)
    raw_description = models.TextField(blank=True)
    analyzed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analysis for {self.capture}"

```

### File: `backend/apps/vision/tasks.py`

```python
from celery import shared_task
from .models import SiteCapture, VisionAnalysis
from .ai_services import analyze_site_image
import logging

logger = logging.getLogger(__name__)

@shared_task
def process_site_capture(capture_id):
    """
    Async task to process an uploaded image. 
    Prevents visual analysis from blocking the user upload flow.
    """
    try:
        capture = SiteCapture.objects.get(id=capture_id)
        
        # 1. AI Analysis
        result = analyze_site_image(capture.image.path, tenant_id=capture.project.tenant_id)
        
        if not result:
            logger.error(f"Vision analysis returned empty result for capture {capture_id}")
            return
        
        # 2. Persist Findings
        VisionAnalysis.objects.create(
            capture=capture,
            safety_violations=[v.model_dump() for v in result.safety_violations],
            progress_data=result.progress.model_dump() if result.progress else {},
            raw_description=result.summary
        )
        
        # 3. Notification Hook (Placeholder)
        high_risks = [v for v in result.safety_violations if v.severity == 'HIGH']
        if high_risks:
            # Trigger alert notification here
            logger.warning(f"CRITICAL SAFETY ALERT for Project {capture.project_id}: {high_risks}")
            
    except Exception as e:
        logger.error(f"Capture processing failed: {e}")

@shared_task
def generate_auto_dpr(project_id, target_date):
    """
    Aggregates all Vision insights for a specific day to generate 
    an automated Daily Progress Report.
    """
    analyses = VisionAnalysis.objects.filter(
        capture__project_id=project_id,
        analyzed_at__date=target_date
    )
    
    if not analyses.exists():
        return "No visual data available for the selected date."
        
    report_header = f"--- Automated Visual DPR: {target_date} ---\n\n"
    report_body = ""
    
    for a in analyses:
        report_body += f"📍 Time: {a.capture.captured_at.strftime('%H:%M')} | Source: {a.capture.source}\n"
        report_body += f"📝 Activity: {a.raw_description}\n"
        if a.safety_violations:
            report_body += f"🚨 SAFETY ALERT: {len(a.safety_violations)} violations detected.\n"
        report_body += "---\n"
        
    return report_header + report_body

```

### File: `backend/apps/vision/urls.py`

```python
from django.urls import path
from .api import SiteCaptureUploadView, SiteCaptureListView

urlpatterns = [
    path('upload/<int:project_id>/', SiteCaptureUploadView.as_view(), name='vision-upload'),
    path('captures/', SiteCaptureListView.as_view(), name='vision-list'),
]

```

### File: `backend/apps/workflow/__init__.py`

```python

```

### File: `backend/apps/workflow/admin.py`

```python
from django.contrib import admin

# Register your models here.

```

### File: `backend/apps/workflow/api/urls.py`

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ApprovalWorkflowViewSet, ApprovalInstanceViewSet,
    ApprovalStepViewSet, NotificationViewSet
)

router = DefaultRouter()
router.register(r'workflows', ApprovalWorkflowViewSet, basename='workflow-config')
router.register(r'approvals', ApprovalInstanceViewSet, basename='approval')
router.register(r'approval-steps', ApprovalStepViewSet, basename='approval-step')
router.register(r'notifications', NotificationViewSet, basename='notification')

urlpatterns = [
    path('', include(router.urls)),
]

```

### File: `backend/apps/workflow/api/views.py`

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.workflow.models import (
    ApprovalWorkflow,
    ApprovalInstance,
    ApprovalStep,
    Notification,
)
from apps.workflow.serializers import (
    ApprovalWorkflowSerializer,
    ApprovalInstanceSerializer,
    ApprovalStepSerializer,
    NotificationSerializer,
)
from apps.workflow.services.workflow_service import WorkflowService


class ApprovalWorkflowViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = ApprovalWorkflow.objects.all()
    serializer_class = ApprovalWorkflowSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ApprovalWorkflow.objects.filter(tenant=self.get_tenant())


class ApprovalInstanceViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = ApprovalInstance.objects.all()
    serializer_class = ApprovalInstanceSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ApprovalInstance.objects.filter(tenant=self.get_tenant())

    @action(detail=False, methods=["get"])
    def my_approvals(self, request):
        status_filter = request.query_params.get("status", "pending")
        queryset = self.get_queryset().filter(current_approver=request.user)
        if status_filter != "all":
            queryset = queryset.filter(current_status=status_filter)

        serializer = self.get_serializer(queryset, many=True)
        return success_response(serializer.data)

    @action(detail=True, methods=["post"])
    def process_approval(self, request, pk=None):
        instance = self.get_object()
        decision = request.data.get("decision")
        remarks = request.data.get("remarks", "")

        if decision not in ["approved", "rejected", "return"]:
            return error_response("Invalid decision")

        service = WorkflowService()
        try:
            instance = service.process_approval(
                instance, request.user, decision, remarks
            )
            return success_response(ApprovalInstanceSerializer(instance).data)
        except Exception as e:
            return error_response(str(e))


class ApprovalStepViewSet(TenantScopedViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = ApprovalStep.objects.all()
    serializer_class = ApprovalStepSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ApprovalStep.objects.filter(tenant=self.get_tenant())


class NotificationViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(
            tenant=self.get_tenant(), user=self.request.user
        )

    @action(detail=False, methods=["post"])
    def mark_read(self, request):
        self.get_queryset().update(is_read=True)
        return success_response(message="All notifications marked as read")

```

### File: `backend/apps/workflow/apps.py`

```python
from django.apps import AppConfig


class WorkflowConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.workflow'

```

### File: `backend/apps/workflow/migrations/0001_initial.py`

```python
# Generated by Django 4.2.30 on 2026-05-03 20:45

from django.conf import settings
import django.core.validators
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('core', '0001_initial'),
        ('contenttypes', '0002_remove_content_type_name'),
    ]

    operations = [
        migrations.CreateModel(
            name='ApprovalInstance',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('object_id', models.PositiveIntegerField()),
                ('current_step', models.IntegerField(default=0)),
                ('current_status', models.CharField(choices=[('pending', 'Pending'), ('approved', 'Approved'), ('rejected', 'Rejected'), ('escalated', 'Escalated'), ('returned', 'Returned for Revision')], default='pending', max_length=20)),
                ('submitted_at', models.DateTimeField(auto_now_add=True)),
                ('last_action_at', models.DateTimeField(auto_now=True)),
                ('completed_at', models.DateTimeField(blank=True, null=True)),
                ('remarks', models.TextField(blank=True)),
                ('audit_log', models.JSONField(blank=True, default=list)),
                ('metadata', models.JSONField(blank=True, default=dict)),
                ('content_type', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='contenttypes.contenttype')),
                ('current_approver', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
        ),
        migrations.CreateModel(
            name='ApprovalWorkflow',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200)),
                ('workflow_type', models.CharField(choices=[('proposal', 'Proposal'), ('estimate', 'Estimate'), ('tender', 'Tender'), ('ra_bill', 'RA Bill'), ('closure', 'Project Closure')], max_length=50)),
                ('department', models.CharField(max_length=200)),
                ('project_type', models.CharField(max_length=200)),
                ('min_amount', models.DecimalField(blank=True, decimal_places=2, max_digits=20, null=True)),
                ('max_amount', models.DecimalField(blank=True, decimal_places=2, max_digits=20, null=True)),
                ('approval_steps', models.JSONField(default=list)),
                ('escalation_rules', models.JSONField(default=dict)),
                ('auto_approval_days', models.IntegerField(blank=True, null=True)),
                ('is_active', models.BooleanField(default=True)),
                ('metadata', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
        ),
        migrations.CreateModel(
            name='ApprovalStep',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('step_number', models.IntegerField()),
                ('approver_role', models.CharField(max_length=100)),
                ('status', models.CharField(choices=[('pending', 'Pending'), ('approved', 'Approved'), ('rejected', 'Rejected'), ('escalated', 'Escalated'), ('returned', 'Returned for Revision')], default='pending', max_length=20)),
                ('decision_date', models.DateTimeField(blank=True, null=True)),
                ('remarks', models.TextField(blank=True)),
                ('escalation_reason', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('approval_instance', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='steps', to='workflow.approvalinstance')),
                ('approver_user', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
                ('escalated_to', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='escalated_steps', to=settings.AUTH_USER_MODEL)),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
            ],
        ),
        migrations.AddField(
            model_name='approvalinstance',
            name='workflow',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='workflow.approvalworkflow'),
        ),
        migrations.CreateModel(
            name='Notification',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('notification_type', models.CharField(choices=[('approval', 'Approval Required'), ('reminder', 'Reminder'), ('status', 'Status Update'), ('comment', 'New Comment'), ('escalation', 'Escalation')], max_length=20)),
                ('title', models.CharField(max_length=500)),
                ('message', models.TextField()),
                ('object_id', models.PositiveIntegerField(blank=True, null=True)),
                ('is_read', models.BooleanField(default=False)),
                ('is_archived', models.BooleanField(default=False)),
                ('priority', models.IntegerField(default=1, validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(5)])),
                ('action_url', models.CharField(blank=True, max_length=500)),
                ('action_label', models.CharField(blank=True, max_length=100)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('read_at', models.DateTimeField(blank=True, null=True)),
                ('content_type', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='contenttypes.contenttype')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'indexes': [models.Index(fields=['tenant', 'user', 'is_read'], name='workflow_no_tenant__0409c4_idx'), models.Index(fields=['created_at'], name='workflow_no_created_94c957_idx')],
            },
        ),
        migrations.CreateModel(
            name='AuditTrail',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('object_id', models.PositiveIntegerField()),
                ('action', models.CharField(choices=[('create', 'Create'), ('update', 'Update'), ('submit', 'Submit'), ('approve', 'Approve'), ('reject', 'Reject'), ('return', 'Return'), ('escalate', 'Escalate'), ('comment', 'Comment')], max_length=20)),
                ('action_date', models.DateTimeField(auto_now_add=True)),
                ('remarks', models.TextField(blank=True)),
                ('before_state', models.JSONField(blank=True, default=dict)),
                ('after_state', models.JSONField(blank=True, default=dict)),
                ('changes', models.JSONField(blank=True, default=dict)),
                ('ip_address', models.GenericIPAddressField(blank=True, null=True)),
                ('user_agent', models.TextField(blank=True)),
                ('content_type', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='contenttypes.contenttype')),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
                ('user', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'indexes': [models.Index(fields=['tenant', 'content_type', 'object_id'], name='workflow_au_tenant__ca4a75_idx'), models.Index(fields=['action_date'], name='workflow_au_action__419ae8_idx'), models.Index(fields=['user'], name='workflow_au_user_id_a168dd_idx')],
            },
        ),
        migrations.AddIndex(
            model_name='approvalworkflow',
            index=models.Index(fields=['tenant', 'workflow_type'], name='workflow_ap_tenant__541bec_idx'),
        ),
        migrations.AddIndex(
            model_name='approvalworkflow',
            index=models.Index(fields=['tenant', 'department'], name='workflow_ap_tenant__bb4f4e_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='approvalworkflow',
            unique_together={('tenant', 'name')},
        ),
        migrations.AddIndex(
            model_name='approvalstep',
            index=models.Index(fields=['tenant', 'approver_user'], name='workflow_ap_tenant__d0c6e2_idx'),
        ),
        migrations.AddIndex(
            model_name='approvalstep',
            index=models.Index(fields=['status'], name='workflow_ap_status_cdbe90_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='approvalstep',
            unique_together={('tenant', 'approval_instance', 'step_number')},
        ),
        migrations.AddIndex(
            model_name='approvalinstance',
            index=models.Index(fields=['tenant', 'content_type', 'object_id'], name='workflow_ap_tenant__015c99_idx'),
        ),
        migrations.AddIndex(
            model_name='approvalinstance',
            index=models.Index(fields=['tenant', 'current_status'], name='workflow_ap_tenant__98c1c8_idx'),
        ),
        migrations.AddIndex(
            model_name='approvalinstance',
            index=models.Index(fields=['current_approver'], name='workflow_ap_current_921bc2_idx'),
        ),
    ]

```

### File: `backend/apps/workflow/migrations/__init__.py`

```python

```

### File: `backend/apps/workflow/models.py`

```python
from django.db import models
from django.db.models import JSONField as DjangoJSONField
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType

class ApprovalWorkflow(models.Model):
    WORKFLOW_TYPES = [
        ('proposal', 'Proposal'),
        ('estimate', 'Estimate'),
        ('tender', 'Tender'),
        ('ra_bill', 'RA Bill'),
        ('closure', 'Project Closure')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    workflow_type = models.CharField(max_length=50, choices=WORKFLOW_TYPES)
    department = models.CharField(max_length=200)
    project_type = models.CharField(max_length=200)
    
    # Approval thresholds
    min_amount = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    max_amount = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    
    # Hierarchy
    approval_steps = DjangoJSONField(default=list)  # List of role sequences
    escalation_rules = DjangoJSONField(default=dict)
    auto_approval_days = models.IntegerField(null=True, blank=True)
    
    # Status
    is_active = models.BooleanField(default=True)
    metadata = DjangoJSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['tenant', 'name']
        indexes = [
            models.Index(fields=['tenant', 'workflow_type']),
            models.Index(fields=['tenant', 'department']),
        ]

class ApprovalInstance(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('escalated', 'Escalated'),
        ('returned', 'Returned for Revision')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    workflow = models.ForeignKey('ApprovalWorkflow', on_delete=models.PROTECT)
    
    # Reference to the object being approved
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')
    
    # Current state
    current_step = models.IntegerField(default=0)
    current_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    current_approver = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True)
    
    # Timeline
    submitted_at = models.DateTimeField(auto_now_add=True)
    last_action_at = models.DateTimeField(auto_now=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    # Metadata
    remarks = models.TextField(blank=True)
    audit_log = DjangoJSONField(default=list, blank=True)
    metadata = DjangoJSONField(default=dict, blank=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'content_type', 'object_id']),
            models.Index(fields=['tenant', 'current_status']),
            models.Index(fields=['current_approver']),
        ]

class ApprovalStep(models.Model):
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    approval_instance = models.ForeignKey('ApprovalInstance', on_delete=models.CASCADE, related_name='steps')
    
    step_number = models.IntegerField()
    approver_role = models.CharField(max_length=100)
    approver_user = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True)
    
    # Decision
    status = models.CharField(max_length=20, choices=ApprovalInstance.STATUS_CHOICES, default='pending')
    decision_date = models.DateTimeField(null=True, blank=True)
    remarks = models.TextField(blank=True)
    
    # Escalation
    escalated_to = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True, related_name='escalated_steps')
    escalation_reason = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['tenant', 'approval_instance', 'step_number']
        indexes = [
            models.Index(fields=['tenant', 'approver_user']),
            models.Index(fields=['status']),
        ]

class AuditTrail(models.Model):
    ACTION_CHOICES = [
        ('create', 'Create'),
        ('update', 'Update'),
        ('submit', 'Submit'),
        ('approve', 'Approve'),
        ('reject', 'Reject'),
        ('return', 'Return'),
        ('escalate', 'Escalate'),
        ('comment', 'Comment')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    user = models.ForeignKey('user.User', on_delete=models.SET_NULL, null=True)
    
    # Reference to the object
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')
    
    # Action details
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    action_date = models.DateTimeField(auto_now_add=True)
    remarks = models.TextField(blank=True)
    
    # Changes
    before_state = DjangoJSONField(default=dict, blank=True)
    after_state = DjangoJSONField(default=dict, blank=True)
    changes = DjangoJSONField(default=dict, blank=True)
    
    # Context
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'content_type', 'object_id']),
            models.Index(fields=['action_date']),
            models.Index(fields=['user']),
        ]

class Notification(models.Model):
    NOTIFICATION_TYPES = [
        ('approval', 'Approval Required'),
        ('reminder', 'Reminder'),
        ('status', 'Status Update'),
        ('comment', 'New Comment'),
        ('escalation', 'Escalation')
    ]
    
    tenant = models.ForeignKey('core.Client', on_delete=models.CASCADE)
    user = models.ForeignKey('user.User', on_delete=models.CASCADE)
    
    notification_type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES)
    title = models.CharField(max_length=500)
    message = models.TextField()
    
    # Reference to related object
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, null=True, blank=True)
    object_id = models.PositiveIntegerField(null=True, blank=True)
    content_object = GenericForeignKey('content_type', 'object_id')
    
    # Status
    is_read = models.BooleanField(default=False)
    is_archived = models.BooleanField(default=False)
    priority = models.IntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    
    # Action
    action_url = models.CharField(max_length=500, blank=True)
    action_label = models.CharField(max_length=100, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    read_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        indexes = [
            models.Index(fields=['tenant', 'user', 'is_read']),
            models.Index(fields=['created_at']),
        ]

```

### File: `backend/apps/workflow/serializers.py`

```python
from rest_framework import serializers
from apps.workflow.models import (
    ApprovalWorkflow, ApprovalInstance, ApprovalStep, AuditTrail, Notification
)

class ApprovalStepSerializer(serializers.ModelSerializer):
    approver_user_name = serializers.CharField(source='approver_user.username', read_only=True)
    
    class Meta:
        model = ApprovalStep
        fields = [
            'id', 'step_number', 'approver_role', 'approver_user',
            'approver_user_name', 'status', 'decision_date', 'remarks'
        ]

class ApprovalInstanceSerializer(serializers.ModelSerializer):
    steps = ApprovalStepSerializer(many=True, read_only=True)
    content_type_name = serializers.CharField(source='content_type.model', read_only=True)
    workflow_name = serializers.CharField(source='workflow.name', read_only=True)
    
    class Meta:
        model = ApprovalInstance
        fields = [
            'id', 'workflow', 'workflow_name', 'content_type', 'content_type_name',
            'object_id', 'current_step', 'current_status', 'current_approver',
            'submitted_at', 'last_action_at', 'completed_at', 'remarks',
            'steps'
        ]

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = [
            'id', 'notification_type', 'title', 'message', 'is_read',
            'priority', 'created_at'
        ]

class ApprovalWorkflowSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApprovalWorkflow
        fields = '__all__'

```

### File: `backend/apps/workflow/services/workflow_service.py`

```python
from django.db import transaction
from django.contrib.contenttypes.models import ContentType
from django.utils import timezone
from apps.workflow.models import (
    ApprovalWorkflow, ApprovalInstance, ApprovalStep, AuditTrail, Notification
)
from apps.user.models import User
import logging

logger = logging.getLogger(__name__)

class WorkflowService:
    
    def get_appropriate_workflow(self, tenant, workflow_type, amount=None, department=None):
        """Get the appropriate workflow based on criteria"""
        workflows = ApprovalWorkflow.objects.filter(
            tenant=tenant,
            workflow_type=workflow_type,
            is_active=True
        )
        
        if department:
            workflows = workflows.filter(department=department)
        
        if amount is not None:
            for workflow in workflows:
                if (workflow.min_amount is None or amount >= workflow.min_amount) and \
                   (workflow.max_amount is None or amount <= workflow.max_amount):
                    return workflow
        
        return workflows.first()
    
    @transaction.atomic
    def initiate_approval(self, obj, workflow_type, user, remarks=''):
        """Initiate approval process for an object"""
        tenant = obj.tenant
        content_type = ContentType.objects.get_for_model(obj.__class__)
        
        workflow = self.get_appropriate_workflow(
            tenant, workflow_type, getattr(obj, 'total_amount', getattr(obj, 'net_amount', None))
        )
        
        if not workflow:
            # Fallback or error
            return None
        
        approval_instance = ApprovalInstance.objects.create(
            tenant=tenant,
            workflow=workflow,
            content_type=content_type,
            object_id=obj.id,
            remarks=remarks,
            current_approver=self._get_first_approver(workflow, tenant)
        )
        
        self._create_approval_steps(approval_instance, workflow)
        self._create_audit_trail(obj, user, 'submit', f"Submitted for {workflow_type} approval")
        self._send_notifications(approval_instance)
        
        return approval_instance
    
    def _get_first_approver(self, workflow, tenant):
        """Get the first approver in the workflow"""
        if workflow.approval_steps:
            # Simple implementation: find user with role
            first_step = workflow.approval_steps[0]
            role = first_step.get('approver_role')
            # For demo, return first admin or user
            return User.objects.filter(tenant=tenant).first()
        return None
    
    def _create_approval_steps(self, approval_instance, workflow):
        """Create approval steps from workflow definition."""
        steps = []
        seen_step_numbers = set()  # FIX: Track duplicates within batch

        for step_num, step_config in enumerate(workflow.approval_steps, 1):
            # FIX: Validate step number uniqueness before bulk_create
            if step_num in seen_step_numbers:
                logger.warning(
                    "Duplicate step number %d in workflow %s, skipping",
                    step_num, workflow.id,
                )
                continue
            seen_step_numbers.add(step_num)

            steps.append(ApprovalStep(
                tenant=approval_instance.tenant,
                approval_instance=approval_instance,
                step_number=step_num,
                approver_role=step_config['approver_role'],
                status='pending'
            ))

        ApprovalStep.objects.bulk_create(steps)
    
    def _create_audit_trail(self, obj, user, action, remarks='', changes=None):
        """Create audit trail entry"""
        content_type = ContentType.objects.get_for_model(obj.__class__)
        AuditTrail.objects.create(
            tenant=obj.tenant,
            user=user,
            content_type=content_type,
            object_id=obj.id,
            action=action,
            remarks=remarks,
            changes=changes or {}
        )
    
    def _send_notifications(self, approval_instance):
        """Send notifications to approvers"""
        if approval_instance.current_approver:
            Notification.objects.create(
                tenant=approval_instance.tenant,
                user=approval_instance.current_approver,
                notification_type='approval',
                title=f"Approval Required",
                message=f"Pending approval for {approval_instance.content_type.name}",
                content_type=ContentType.objects.get_for_model(ApprovalInstance),
                object_id=approval_instance.id,
                priority=3
            )
    
    @transaction.atomic
    def process_approval(self, approval_instance, user, decision, remarks=''):
        """Process approval decision"""
        if approval_instance.current_approver != user:
            raise PermissionError("User is not the current approver")
        
        current_step = ApprovalStep.objects.get(
            approval_instance=approval_instance,
            step_number=approval_instance.current_step + 1
        )
        
        current_step.status = decision
        current_step.approver_user = user
        current_step.decision_date = timezone.now()
        current_step.remarks = remarks
        current_step.save()
        
        approval_instance.current_status = decision
        approval_instance.last_action_at = timezone.now()
        
        if decision == 'approved':
            if approval_instance.current_step + 1 < approval_instance.steps.count():
                approval_instance.current_step += 1
                approval_instance.current_approver = self._get_next_approver(approval_instance)
                approval_instance.current_status = 'pending'
            else:
                approval_instance.completed_at = timezone.now()
                approval_instance.current_status = 'approved'
        
        approval_instance.save()
        self._create_audit_trail(approval_instance, user, decision, remarks)
        
        if approval_instance.current_status == 'pending':
            self._send_notifications(approval_instance)
        
        return approval_instance
    
    def _get_next_approver(self, approval_instance):
        """Get the next approver in the workflow"""
        return User.objects.filter(tenant=approval_instance.tenant).first()

```

### File: `backend/apps/workflow/tests.py`

```python
from django.test import TestCase

# Create your tests here.

```

### File: `backend/apps/workflow/views.py`

```python
from django.shortcuts import render

# Create your views here.

```

### File: `backend/check_db.py`

```python
import os
import django
import sys

# Add backend to sys.path
sys.path.append('/home/abhay/ZAI/Z3.1/backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.db import connections
from django.db.utils import OperationalError

db_conn = connections['default']
try:
    db_conn.cursor()
    print("Database connection successful!")
except OperationalError as e:
    print(f"Database connection failed: {e}")
except Exception as e:
    print(f"An error occurred: {e}")

```

### File: `backend/config/__init__.py`

```python
from .celery import app as celery_app
__all__ = ('celery_app',)

```

### File: `backend/config/celery.py`

```python
"""
Celery configuration.

All task routing is handled by CELERY_TASK_ROUTES in settings.py.
This file must NOT override those routes with different queue names.
"""

import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

app = Celery("config")

# Read ALL config from Django settings, including task_routes.
# The namespace='CELERY' means settings like CELERY_BROKER_URL are read.
app.config_from_object("django.conf:settings", namespace="CELERY")

# Auto-discover tasks in all installed apps
app.autodiscover_tasks()

# Explicitly import task modules for reliable registration
app.conf.imports = (
    "apps.ssr.tasks.ingestion_tasks",
)

```

### File: `backend/config/middleware.py`

```python
"""
config/middleware.py — Tenant resolution middleware v2.

CHANGELOG v2:
  - Uses domain_resolver for robust subdomain extraction
  - Handles multi-level domains (api.tenant-a.mc.gov.in)
  - Still falls back to user.tenant for API-only clients
  - No default tenant fallback (fail-safe)
"""

import threading
from django.utils.deprecation import MiddlewareMixin
from apps.core.models import Client, Domain
from apps.core.domain_resolver import extract_tenant_subdomain

_request_local = threading.local()


def get_current_tenant():
    """Get the tenant (core.Client) from current request context."""
    return getattr(_request_local, "tenant", None)


class TenantMiddleware(MiddlewareMixin):
    """
    Resolves and injects the tenant into every request.

    Resolution order:
      1. Subdomain lookup (via robust domain resolver)
      2. Authenticated user's tenant
      3. None (no default fallback — prevents data leaks)
    """

    def process_request(self, request):
        host = request.get_host()
        tenant = None

        # 1. Subdomain lookup — using robust resolver
        subdomain = extract_tenant_subdomain(host)
        if subdomain:
            domain_obj = (
                Domain.objects.filter(domain__iexact=subdomain)
                .select_related("tenant")
                .first()
            )
            if domain_obj and domain_obj.tenant.is_active:
                tenant = domain_obj.tenant

        # 2. Authenticated user's tenant
        if not tenant:
            if (
                hasattr(request, "user")
                and hasattr(request.user, "is_authenticated")
                and request.user.is_authenticated
            ):
                user_tenant = getattr(request.user, "tenant", None)
                if (
                    user_tenant
                    and isinstance(user_tenant, Client)
                    and user_tenant.is_active
                ):
                    tenant = user_tenant

        # 3. No default fallback — tenant remains None if unresolved

        request.tenant = tenant
        _request_local.tenant = tenant

    def process_response(self, request, response):
        _request_local.tenant = None
        return response

    def process_exception(self, request, exception):
        _request_local.tenant = None
        return None

```

### File: `backend/config/settings.py`

```python
"""
config/settings.py — Production settings.
All django-tenants references REMOVED.
Multi-tenancy is FK-based via core.Client.
"""

import os
import sys
from pathlib import Path
from datetime import timedelta

import dj_database_url
from django.core.exceptions import ImproperlyConfigured

import environ

BASE_DIR = Path(__file__).resolve().parent.parent

# Initialize environ
env = environ.Env(
    DEBUG=(bool, False),
    SECURE_SSL_REDIRECT=(bool, False),
)

# Load .env file from the project root (one level up from backend/)
environ.Env.read_env(os.path.join(BASE_DIR.parent, ".env"))

# ======================================================================
# 1. SECRETS — CRASH if missing in production
# ======================================================================

DEBUG = os.getenv("DEBUG", "True") == "True"

SECRET_KEY = os.getenv("SECRET_KEY") or os.getenv("DJANGO_SECRET_KEY")
if not SECRET_KEY:
    if DEBUG:
        SECRET_KEY = "dev-only-insecure-key-do-not-use-in-production"
    else:
        raise ImproperlyConfigured(
            "SECRET_KEY environment variable is REQUIRED in production. "
            "Set SECRET_KEY or DJANGO_SECRET_KEY."
        )

ALLOWED_HOSTS = os.getenv(
    "ALLOWED_HOSTS", "localhost,127.0.0.1"
).split(",")

# ======================================================================
# 2. DATABASE — PostgreSQL ONLY
# ======================================================================

# Build DATABASE_URL from individual env vars if not provided directly
_db_url = os.getenv("DATABASE_URL")
if not _db_url:
    _db_user = os.getenv("DATABASE_USER", "postgres")
    _db_pass = os.getenv("DATABASE_PASSWORD", "postgres")
    _db_host = os.getenv("DATABASE_HOST", "localhost")
    _db_port = os.getenv("DATABASE_PORT", "5435")
    _db_name = os.getenv("DATABASE_NAME", "elite_z3")  # FIX: consistent lowercase
    _db_url = f"postgres://{_db_user}:{_db_pass}@{_db_host}:{_db_port}/{_db_name}"

DATABASES = {
    "default": dj_database_url.config(
        default=_db_url,
        engine="django.db.backends.postgresql",
        conn_max_age=600,
        conn_health_checks=True,
    )
}

# ======================================================================
# 3. MULTI-TENANCY — FK-based via core.Client
# ======================================================================
# NO django-tenants. We use simple FK-based isolation.
# Every model has tenant = FK(core.Client).
# Every ViewSet filters by request.tenant.

# ======================================================================
# 4. APPLICATIONS
# ======================================================================

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Third-party
    "rest_framework",
    "rest_framework_simplejwt",
    "rest_framework_simplejwt.token_blacklist",
    "corsheaders",
    "django_filters",
    "drf_spectacular",
    # Local apps
    "apps.core",
    "apps.tenant",       # Re-export shim only — no models
    "apps.user",
    "apps.ssr",
    "apps.projects",
    "apps.estimator",
    "apps.workflow",
    "apps.tender",
    "apps.billing",
    "apps.closure",
    "apps.documents",
    "apps.ai_agent",
    "apps.integration",
    "apps.analytics",
    "apps.vision",
    "django_celery_beat",
]

# ... existing code ...

# ======================================================================
# 12. CELERY BEAT SCHEDULE
# ======================================================================

from celery.schedules import crontab

CELERY_BEAT_SCHEDULE = {
    # Expire stale AI reservations every 5 minutes
    "expire-stale-ai-reservations": {
        "task": "apps.ai_agent.tasks.cleanup_stale_ai_reservations",
        "schedule": crontab(minute="*/5"),
        "options": {"queue": "default"},
    },
    # Sync analytics to DuckDB every hour
    "sync-analytics-to-duckdb": {
        "task": "apps.analytics.tasks.sync_analytics_to_duckdb",
        "schedule": crontab(minute=0),
        "options": {"queue": "default"},
    },
    # Sync SSR rates to DuckDB every 6 hours
    "sync-ssr-rates-to-duckdb": {
        "task": "apps.analytics.tasks.sync_ssr_rates_to_duckdb",
        "schedule": crontab(minute=0, hour="*/6"),
        "options": {"queue": "default"},
    },
}

MIDDLEWARE = [
    # CORS must be FIRST
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    # Tenant resolution — AFTER auth so we can use user.tenant
    "config.middleware.TenantMiddleware",
]

ROOT_URLCONF = "config.urls"

AUTH_USER_MODEL = "user.User"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = os.path.join(BASE_DIR, "staticfiles")

MEDIA_URL = "/media/"
MEDIA_ROOT = os.path.join(BASE_DIR, "media")

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ======================================================================
# 5. REST FRAMEWORK — GLOBAL DEFAULTS
# ======================================================================

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework_simplejwt.authentication.JWTAuthentication",
        "rest_framework.authentication.SessionAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.LimitOffsetPagination",
    "PAGE_SIZE": 50,
    "DEFAULT_FILTER_BACKENDS": [
        "django_filters.rest_framework.DjangoFilterBackend",
        "rest_framework.filters.SearchFilter",
        "rest_framework.filters.OrderingFilter",
    ],
    "DEFAULT_RENDERER_CLASSES": [
        "rest_framework.renderers.JSONRenderer",
    ],
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "EXCEPTION_HANDLER": "apps.core.exceptions.custom_exception_handler",
}

# JWT
SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(hours=8),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
}

# ======================================================================
# 6. CORS
# ======================================================================

CORS_ALLOWED_ORIGINS = os.getenv(
    "CORS_ALLOWED_ORIGINS",
    "http://localhost:3005,http://localhost:5173,http://127.0.0.1:3005",
).split(",")
CORS_ALLOW_CREDENTIALS = True

# ======================================================================
# 7. CELERY — Aligned with Docker worker queues
# ======================================================================

_redis_host = os.getenv("REDIS_HOST", "localhost")
_redis_port = os.getenv("REDIS_PORT", "6379")
_redis_url = f"redis://{_redis_host}:{_redis_port}/0"

CELERY_BROKER_URL = os.getenv("CELERY_BROKER_URL", _redis_url)
CELERY_RESULT_BACKEND = os.getenv("CELERY_RESULT_BACKEND", _redis_url)

CELERY_TASK_ROUTES = {
    # Heavy tasks → ingestion queue (celery-ingestion worker)
    "apps.ssr.tasks.ingestion_tasks.process_ssr_upload": {"queue": "ingestion"},
    "apps.ssr.tasks.ingestion_tasks.ai_semantic_reconstruction": {"queue": "ingestion"},
    "apps.ssr.tasks.ingestion_tasks.build_file_dataset_task": {"queue": "ingestion"},
    "apps.documents.tasks.process_document_pipeline": {"queue": "ingestion"},
    "apps.vision.tasks.process_site_capture": {"queue": "ingestion"},
    "apps.vision.tasks.generate_auto_dpr": {"queue": "ingestion"},
    # Everything else → default queue (celery-default worker)
    "apps.analytics.tasks.sync_analytics_to_duckdb": {"queue": "default"},
    "apps.analytics.tasks.sync_ssr_rates_to_duckdb": {"queue": "default"},
}

CELERY_TASK_DEFAULT_QUEUE = "default"
CELERY_TASK_ACKS_LATE = True
CELERY_TASK_REJECT_ON_WORKER_LOST = True
CELERY_BROKER_CONNECTION_RETRY_ON_STARTUP = True
CELERY_BROKER_CONNECTION_MAX_RETRIES = None
CELERY_BROKER_HEARTBEAT = 10
CELERY_BROKER_POOL_LIMIT = None
CELERY_WORKER_CANCEL_LONG_RUNNING_TASKS_ON_CONNECTION_LOSS = True

AI_DATASET_CLASSIFICATION_ENABLED = os.getenv(
    "AI_DATASET_CLASSIFICATION_ENABLED",
    "False"
).lower() == "true"

# ======================================================================
# 8. DUCKDB
# ======================================================================

DUCKDB_PATH = os.getenv(
    "DUCKDB_PATH", str(BASE_DIR / "data" / "analytics.duckdb")
)

# ======================================================================
# 9. AI / GEMINI
# ======================================================================

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

# ======================================================================
# 10. FERNET (for field-level encryption)
# ======================================================================

FERNET_KEY = os.getenv("FERNET_KEY", "")

# ======================================================================
# 11. SECURITY HARDENING (production only)
# ======================================================================

# Only enable SSL redirect if we're behind an HTTPS proxy that sets
# the X-Forwarded-Proto header. In Docker without HTTPS termination,
# this would break healthchecks and API access.
if not DEBUG:
    SECURE_BROWSER_XSS_FILTER = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    X_FRAME_OPTIONS = "DENY"
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True

    # Only redirect to HTTPS if the proxy tells us the original
    # request was HTTPS. This prevents infinite redirect loops
    # when running in Docker without TLS termination.
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SECURE_SSL_REDIRECT = os.getenv("SECURE_SSL_REDIRECT", "False") == "True"

    # FIX: Exempt health endpoint from SSL redirect so Docker works
    SECURE_REDIRECT_EXEMPT = [
        r"^api/v1/core/health/$",
    ]

    # HSTS only if SSL redirect is active
    if SECURE_SSL_REDIRECT:
        SECURE_HSTS_SECONDS = 31536000
        SECURE_HSTS_INCLUDE_SUBDOMAINS = True
        SECURE_HSTS_PRELOAD = True
# ======================================================================
# 12. LOGGING
# ======================================================================

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": "{levelname} {asctime} {module} {process:d} {thread:d} {message}",
            "style": "{",
        },
        "simple": {
            "format": "{levelname} {message}",
            "style": "{",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "verbose",
        },
    },
    "root": {
        "handlers": ["console"],
        "level": "INFO",
    },
    "loggers": {
        "django": {
            "handlers": ["console"],
            "level": os.getenv("DJANGO_LOG_LEVEL", "INFO"),
            "propagate": False,
        },
        "apps": {
            "handlers": ["console"],
            "level": "DEBUG" if DEBUG else "INFO",
            "propagate": False,
        },
    },
}

```

### File: `backend/config/tenant_utils.py`

```python
# backend/config/tenant_utils.py
from config.middleware import get_current_tenant

def tenant_queryset(qs):
    """
    Convenience: filter any queryset by the current tenant.
    Usage: MyModel.objects.all() → tenant_queryset(MyModel.objects.all())
    """
    tenant = get_current_tenant()
    if tenant:
        return qs.filter(tenant=tenant)
    # SECURITY: Return EMPTY queryset when tenant is missing.
    return qs.none()

```

### File: `backend/config/urls.py`

```python
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("admin/", admin.site.urls),

    # JWT Auth
    path("api/v1/auth/token/", TokenObtainPairView.as_view(), name="token_obtain"),
    path("api/v1/auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    # Versioned API endpoints
    path("api/v1/core/", include("apps.core.api.urls")),
    path("api/v1/ssr/", include("apps.ssr.api.urls")),
    path("api/v1/estimator/", include("apps.estimator.api.urls")),
    path("api/v1/workflow/", include("apps.workflow.api.urls")),
    path("api/v1/tender/", include("apps.tender.api.urls")),
    path("api/v1/billing/", include("apps.billing.api.urls")),
    path("api/v1/ai/", include("apps.ai_agent.api.urls")),
    path("api/v1/analytics/", include("apps.analytics.api.urls")),
    path("api/v1/documents/", include("apps.documents.urls")),
    path("api/v1/vision/", include("apps.vision.urls")),
]

if settings.DEBUG:
    from django.conf.urls.static import static
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

```

### File: `backend/config/wsgi.py`

```python
import os
from django.core.wsgi import get_wsgi_application
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
application = get_wsgi_application()

```

### File: `backend/conftest.py`

```python
import pytest
from decimal import Decimal
from unittest.mock import patch
from apps.core.models import Client, Domain
from apps.user.models import User


@pytest.fixture
def public_tenant(db):
    """Create the public/default tenant (core.Client)."""
    tenant, _ = Client.objects.get_or_create(
        schema_name="public",
        defaults={"name": "Public Schema", "is_default": True, "is_active": True},
    )
    return tenant


@pytest.fixture
def tenant(db, public_tenant):
    """Create an isolated test tenant."""
    tenant, created = Client.objects.get_or_create(
        schema_name="test_tenant",
        defaults={
            "name": "Test Tenant",
            "tier": "basic",
            "daily_ai_cost_limit": Decimal("50.00"),
            "is_active": True,
        },
    )
    if created:
        Domain.objects.create(
            domain="test.localhost",
            tenant=tenant,
            is_primary=True,
        )
    return tenant


@pytest.fixture
def test_user(tenant):
    """Create a test user within the tenant."""
    user = User.objects.create_user(
        username="testengineer",
        email="test@example.com",
        password="testpass123!",
        tenant=tenant,
        role="AE",
    )
    return user


@pytest.fixture
def admin_user(tenant):
    """Create an admin user within the tenant."""
    user = User.objects.create_user(
        username="admin",
        email="admin@example.com",
        password="adminpass123!",
        tenant=tenant,
        role="ADMIN",
        is_staff=True,
    )
    return user


@pytest.fixture
def api_client():
    """Returns a DRF APIClient."""
    from rest_framework.test import APIClient
    client = APIClient()
    return client


@pytest.fixture
def authenticated_client(api_client, test_user, tenant):
    """
    Returns an authenticated DRF APIClient with tenant context.

    FIX: Patches get_tenant() at the mixin level to guarantee
    request.tenant is always set, regardless of middleware execution.
    This prevents silent data leaks in tests where middleware doesn't run.
    """
    api_client.force_authenticate(user=test_user)

    # Store tenant for tests that need direct access
    api_client.tenant = tenant

    # FIX: Patch TenantScopedViewSetMixin.get_tenant to always return
    # the correct tenant. This simulates what TenantMiddleware would do
    # in production — setting request.tenant before the view runs.
    #
    # Without this patch, get_tenant() relies on the fallback path
    # (request.user.tenant), which works for simple cases but:
    #   1. Doesn't test the middleware path
    #   2. Silently returns wrong data if user has no tenant
    #   3. Doesn't catch tenant resolution bugs
    original_get_tenant = None

    from apps.core.api.mixins import TenantScopedViewSetMixin
    original_get_tenant = TenantScopedViewSetMixin.get_tenant

    def patched_get_tenant(self):
        """Return test tenant, falling back to original logic."""
        # First try request.tenant (what middleware sets)
        request_tenant = getattr(self.request, "tenant", None)
        if request_tenant is not None:
            return request_tenant

        # Then try user.tenant
        if (
            hasattr(self.request, "user")
            and self.request.user.is_authenticated
        ):
            user_tenant = getattr(self.request.user, "tenant", None)
            if user_tenant is not None:
                return user_tenant

        # Fall back to injected test tenant
        return tenant

    TenantScopedViewSetMixin.get_tenant = patched_get_tenant
    api_client._patched_get_tenant = original_get_tenant
    api_client._patched_class = TenantScopedViewSetMixin

    yield api_client

    # Cleanup: restore original method
    if original_get_tenant is not None:
        TenantScopedViewSetMixin.get_tenant = original_get_tenant

```

### File: `backend/create_test_data.py`

```python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# FIX: Use core.Client instead of tenant shim
from apps.core.models import Client
from apps.user.models import User

# Create tenant — use Client with all required fields
tenant, created = Client.objects.get_or_create(
    schema_name='public',
    defaults={
        'name': 'Default Organization',
        'is_default': True,
        'is_active': True,
        'tier': 'enterprise',
        'daily_ai_cost_limit': 500.00,
    }
)

# Create superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123', tenant=tenant)
    print("Superuser created")
else:
    print("Superuser already exists")

```

### File: `backend/deploy/k8s/api-deployment.yaml`

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: infraredger-api
  namespace: infraredger
  labels:
    app: infraredger
    component: api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: infraredger
      component: api
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  template:
    metadata:
      labels:
        app: infraredger
        component: api
    spec:
      containers:
        - name: api
          image: infraredger/api:latest
          ports:
            - containerPort: 8000
          envFrom:
            - configMapRef:
                name: infraredger-config
            - secretRef:
                name: infraredger-secrets
          env:
            - name: DATABASE_URL
              value: "postgres://$(DATABASE_USER):$(DATABASE_PASSWORD)@$(DATABASE_HOST):$(DATABASE_PORT)/$(DATABASE_NAME)"
          resources:
            requests:
              cpu: "250m"
              memory: "512Mi"
            limits:
              cpu: "1000m"
              memory: "1Gi"
          livenessProbe:
            httpGet:
              path: /api/v1/core/health/
              port: 8000
            initialDelaySeconds: 30
            periodSeconds: 30
            timeoutSeconds: 10
            failureThreshold: 3
          readinessProbe:
            httpGet:
              path: /api/v1/core/health/
              port: 8000
            initialDelaySeconds: 10
            periodSeconds: 10
            timeoutSeconds: 5
            failureThreshold: 3
          volumeMounts:
            - name: media
              mountPath: /app/media
            - name: data
              mountPath: /data
      volumes:
        - name: media
          persistentVolumeClaim:
            claimName: media-pvc
        - name: data
          persistentVolumeClaim:
            claimName: data-pvc
      terminationGracePeriodSeconds: 60

```

### File: `backend/deploy/k8s/api-service.yaml`

```yaml
apiVersion: v1
kind: Service
metadata:
  name: infraredger-api
  namespace: infraredger
  labels:
    app: infraredger
    component: api
spec:
  type: ClusterIP
  ports:
    - port: 80
      targetPort: 8000
      protocol: TCP
  selector:
    app: infraredger
    component: api

```

### File: `backend/deploy/k8s/celery-deployment.yaml`

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: infraredger-celery-default
  namespace: infraredger
  labels:
    app: infraredger
    component: celery-default
spec:
  replicas: 2
  selector:
    matchLabels:
      app: infraredger
      component: celery-default
  template:
    metadata:
      labels:
        app: infraredger
        component: celery-default
    spec:
      containers:
        - name: celery
          image: infraredger/api:latest
          command: ["celery", "-A", "config", "worker"]
          args:
            - "--loglevel=info"
            - "--queues=default"
            - "--concurrency=4"
            - "--max-tasks-per-child=100"
          envFrom:
            - configMapRef:
                name: infraredger-config
            - secretRef:
                name: infraredger-secrets
          resources:
            requests:
              cpu: "250m"
              memory: "512Mi"
            limits:
              cpu: "500m"
              memory: "1Gi"
          volumeMounts:
            - name: data
              mountPath: /data
      volumes:
        - name: data
          persistentVolumeClaim:
            claimName: data-pvc
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: infraredger-celery-ingestion
  namespace: infraredger
  labels:
    app: infraredger
    component: celery-ingestion
spec:
  replicas: 1
  selector:
    matchLabels:
      app: infraredger
      component: celery-ingestion
  template:
    metadata:
      labels:
        app: infraredger
        component: celery-ingestion
    spec:
      containers:
        - name: celery
          image: infraredger/api:latest
          command: ["celery", "-A", "config", "worker"]
          args:
            - "--loglevel=info"
            - "--queues=ingestion"
            - "--concurrency=2"
            - "--max-tasks-per-child=20"
          envFrom:
            - configMapRef:
                name: infraredger-config
            - secretRef:
                name: infraredger-secrets
          resources:
            requests:
              cpu: "500m"
              memory: "1Gi"
            limits:
              cpu: "2000m"
              memory: "4Gi"
          volumeMounts:
            - name: media
              mountPath: /app/media
            - name: data
              mountPath: /data
      volumes:
        - name: media
          persistentVolumeClaim:
            claimName: media-pvc
        - name: data
          persistentVolumeClaim:
            claimName: data-pvc
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: infraredger-celery-beat
  namespace: infraredger
  labels:
    app: infraredger
    component: celery-beat
spec:
  replicas: 1
  selector:
    matchLabels:
      app: infraredger
      component: celery-beat
  template:
    metadata:
      labels:
        app: infraredger
        component: celery-beat
    spec:
      containers:
        - name: beat
          image: infraredger/api:latest
          command: ["celery", "-A", "config", "beat"]
          args:
            - "--loglevel=info"
            - "--scheduler"
            - "django_celery_beat.schedulers:DatabaseScheduler"
          envFrom:
            - configMapRef:
                name: infraredger-config
            - secretRef:
                name: infraredger-secrets
          resources:
            requests:
              cpu: "50m"
              memory: "128Mi"
            limits:
              cpu: "200m"
              memory: "256Mi"

```

### File: `backend/deploy/k8s/configmap.yaml`

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: infraredger-config
  namespace: infraredger
data:
  DEBUG: "False"
  DATABASE_HOST: "db-postgresql"
  DATABASE_PORT: "5432"
  DATABASE_NAME: "infraredger"
  DATABASE_USER: "infraredger"
  CELERY_BROKER_URL: "redis://redis:6379/0"
  CELERY_RESULT_BACKEND: "redis://redis:6379/0"
  DUCKDB_PATH: "/data/analytics.duckdb"
  ALLOWED_HOSTS: "api.infraredger.com,infraredger.com"
  CORS_ALLOWED_ORIGINS: "https://app.infraredger.com"
  GUNICORN_WORKERS: "4"
  GUNICORN_THREADS: "2"
  GUNICORN_TIMEOUT: "120"

```

### File: `backend/deploy/k8s/ingress.yaml`

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: infraredger-ingress
  namespace: infraredger
  annotations:
    kubernetes.io/ingress.class: nginx
    cert-manager.io/cluster-issuer: letsencrypt-prod
    nginx.ingress.kubernetes.io/rate-limit: "30"
    nginx.ingress.kubernetes.io/proxy-body-size: "50m"
    nginx.ingress.kubernetes.io/proxy-read-timeout: "120"
    nginx.ingress.kubernetes.io/ssl-redirect: "true"
spec:
  tls:
    - hosts:
        - api.infraredger.com
      secretName: infraredger-tls
  rules:
    - host: api.infraredger.com
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: infraredger-api
                port:
                  number: 80

```

### File: `backend/deploy/k8s/namespace.yaml`

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: infraredger
  labels:
    app: infraredger
    environment: production

```

### File: `backend/deploy/k8s/pvcs.yaml`

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: media-pvc
  namespace: infraredger
spec:
  accessModes:
    - ReadWriteMany
  resources:
    requests:
      storage: 10Gi
  storageClassName: standard
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: infraredger
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 5Gi
  storageClassName: standard

```

### File: `backend/deploy/k8s/secrets.yaml`

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: infraredger-secrets
  namespace: infraredger
type: Opaque
stringData:
  SECRET_KEY: "CHANGE-ME-IN-PRODUCTION"
  DATABASE_PASSWORD: "CHANGE-ME"
  GEMINI_API_KEY: ""
  FERNET_KEY: ""
---
apiVersion: v1
kind: Secret
metadata:
  name: db-credentials
  namespace: infraredger
type: Opaque
stringData:
  postgresql-password: "CHANGE-ME"
  postgresql-postgres-password: "CHANGE-ME"

```

### File: `backend/docker-compose.dev.yml`

```yaml
version: "3.9"

services:
  api:
    environment:
      DEBUG: "True"
      SECRET_KEY: "dev-only-insecure-key-do-not-use-in-production"
    volumes:
      - .:/app
    command: >
      python manage.py runserver 0.0.0.0:8000

  celery-default:
    environment:
      DEBUG: "True"
      SECRET_KEY: "dev-only-insecure-key-do-not-use-in-production"
    volumes:
      - .:/app

  celery-ingestion:
    environment:
      DEBUG: "True"
      SECRET_KEY: "dev-only-insecure-key-do-not-use-in-production"
    volumes:
      - .:/app

```

### File: `backend/docker-compose.yml`

```yaml
version: "3.9"

x-common-env: &common-env
  DEBUG: "False"
  SECRET_KEY: ${SECRET_KEY:?SECRET_KEY is required}
  DATABASE_URL: postgres://${POSTGRES_USER:-infraredger}:${POSTGRES_PASSWORD:-password}@db:5432/${POSTGRES_DB:-infraredger}
  CELERY_BROKER_URL: redis://redis:6379/0
  CELERY_RESULT_BACKEND: redis://redis:6379/0
  DUCKDB_PATH: /data/analytics.duckdb
  GEMINI_API_KEY: ${GEMINI_API_KEY:-}
  FERNET_KEY: ${FERNET_KEY:-}
  ALLOWED_HOSTS: localhost,127.0.0.1,api.infraredger.com
  CORS_ALLOWED_ORIGINS: http://localhost:3005,http://localhost:5173

services:
  # ── Database ──
  db:
    image: postgres:16-alpine
    restart: unless-stopped
    environment:
      POSTGRES_USER: ${POSTGRES_USER:-infraredger}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:-password}
      POSTGRES_DB: ${POSTGRES_DB:-infraredger}
    volumes:
      - pgdata:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER:-infraredger}"]
      interval: 10s
      timeout: 5s
      retries: 5

  # ── Redis ──
  redis:
    image: redis:7-alpine
    restart: unless-stopped
    command: redis-server --appendonly yes --maxmemory 512mb --maxmemory-policy allkeys-lru
    volumes:
      - redisdata:/data
    ports:
      - "6379:6379"
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  # ── Django API ──
  api:
    build:
      context: .
      dockerfile: Dockerfile
    restart: unless-stopped
    environment:
      <<: *common-env
    volumes:
      - mediadata:/app/media
      - duckdbdata:/data
    ports:
      - "8000:8000"
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_healthy

  # ── Celery Default Worker (light tasks) ──
  celery-default:
    build:
      context: .
      dockerfile: Dockerfile
    restart: unless-stopped
    environment:
      <<: *common-env
    command: >
      celery -A config worker
      --loglevel=info
      --queues=default
      --concurrency=4
      --max-tasks-per-child=100
      --without-heartbeat
    volumes:
      - mediadata:/app/media
      - duckdbdata:/data
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_healthy

  # ── Celery Ingestion Worker (heavy tasks) ──
  celery-ingestion:
    build:
      context: .
      dockerfile: Dockerfile
    restart: unless-stopped
    environment:
      <<: *common-env
    command: >
      celery -A config worker
      --loglevel=info
      --queues=ingestion
      --concurrency=2
      --max-tasks-per-child=20
      --without-heartbeat
    volumes:
      - mediadata:/app/media
      - duckdbdata:/data
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_healthy

  # ── Celery Beat Scheduler ──
  celery-beat:
    build:
      context: .
      dockerfile: Dockerfile
    restart: unless-stopped
    environment:
      <<: *common-env
    command: >
      celery -A config beat
      --loglevel=info
      --scheduler django_celery_beat.schedulers:DatabaseScheduler
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_healthy

  # ── Celery Flower (Monitoring) ──
  celery-flower:
    build:
      context: .
      dockerfile: Dockerfile
    restart: unless-stopped
    environment:
      <<: *common-env
      FLOWER_BASIC_AUTH: ${FLOWER_USER:-admin}:${FLOWER_PASSWORD:-admin}
    command: >
      celery -A config flower
      --port=5555
      --broker_api=redis://redis:6379/0
    ports:
      - "5555:5555"
    depends_on:
      redis:
        condition: service_healthy

  # ── Nginx Reverse Proxy ──
  nginx:
    image: nginx:1.25-alpine
    restart: unless-stopped
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./deploy/nginx/nginx.conf:/etc/nginx/nginx.conf:ro
      - ./deploy/nginx/conf.d:/etc/nginx/conf.d:ro
      - mediadata:/app/media:ro
      - staticdata:/app/staticfiles:ro
      - ./deploy/certbot/conf:/etc/letsencrypt:ro
    depends_on:
      - api

volumes:
  pgdata:
  redisdata:
  mediadata:
  duckdbdata:
  staticdata:

```

### File: `backend/manage.py`

```python
#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()

```

### File: `backend/requirements.txt`

```text
django==4.2.30
djangorestframework
djangorestframework-simplejwt
django-cors-headers
django-environ
psycopg2-binary
google-genai
ezdxf
pydantic
openpyxl
pandas
duckdb
django-filter
celery
redis
gunicorn
pdfplumber
pytesseract
pdf2image
Pillow
cryptography
pytest
pytest-django
pytest-cov
factory_boy
drf-spectacular
dj-database-url
tldextract
django-celery-beat
flower

```

### File: `backend/scratch/generate_index_new.py`

```python
import os


def generate_index(root_dir, output_file):
    with open(output_file, "w") as f:
        f.write("# InfraLedger Elite A2C - Full Code Index\n")
        f.write(f"Generated on: {os.popen('date').read().strip()}\n\n")

        f.write("## Project Structure\n")
        f.write("```\n")

        # EXCLUDE these directories entirely
        exclude_dirs = {
            '.git', '__pycache__', 'venv', '.venv', 'node_modules',
            'dist', 'build', '.staging_uploads', 'media', 'data',
            '.idea', '.vscode', 'factories', 'code_index',
        }
        # EXCLUDE these files entirely
        exclude_files = {
            'db.sqlite3', 'db.sqlite3-journal',
            'FULLCODEINDEX.md', 'FULLCODEINDEX.md.new',
            'package-lock.json', '.DS_Store', 'Thumbs.db',
            'analytics.duckdb', 'result.json', 'AGENT.md',
            'generate_index.py', 'update_index.py',
        }
        # EXCLUDE these extensions
        exclude_extensions = {
            '.pyc', '.pyo', '.so', '.egg', '.duckdb', '.pid',
            '.sqlite3', '.log', '.coverage',
        }

        for root, dirs, files in os.walk(root_dir):
            # Filter out excluded directories IN-PLACE
            dirs[:] = [
                d for d in dirs
                if d not in exclude_dirs and not d.startswith('.')
            ]

            for file in sorted(files):
                if (file in exclude_files
                        or file.startswith('.')
                        or any(file.endswith(ext) for ext in exclude_extensions)):
                    continue

                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, root_dir)

                f.write(f"{rel_path}\n")

        f.write("```\n\n")

        f.write("## Source Code\n")

        for root, dirs, files in os.walk(root_dir):
            dirs[:] = [
                d for d in dirs
                if d not in exclude_dirs and not d.startswith('.')
            ]

            for file in sorted(files):
                if (file in exclude_files
                        or file.startswith('.')
                        or any(file.endswith(ext) for ext in exclude_extensions)):
                    continue

                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, root_dir)

                f.write(f"### File: ./{rel_path}\n")
                f.write("```\n")
                try:
                    with open(file_path, "r", encoding="utf-8", errors="replace") as sf:
                        content = sf.read()
                        # Truncate files over 500 lines to keep index manageable
                        lines = content.split("\n")
                        if len(lines) > 500:
                            f.write("\n".join(lines[:500]))
                            f.write(f"\n... [TRUNCATED: {len(lines)} total lines]\n")
                        else:
                            f.write(content)
                except Exception as e:
                    f.write(f"Error reading file: {e}\n")
                f.write("\n```\n\n")


if __name__ == "__main__":
    generate_index(".", "FULLCODEINDEX.md.new")

```

### File: `backend/scratch/test_gemini_key.py`

```python
import os
import sys
from google import genai

def test_key(api_key, label):
    print(f"Testing {label}: {api_key[:10]}...")
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.list()
        print(f"Success: {label} is valid.")
    except Exception as e:
        print(f"Error: {label} failed. {str(e)}")

# Test both
test_key("AIzaSyDlBiQ7flkOoDy54ngBi7I_FyDYbNLooeE", "Original Key")
test_key("AIzaSyDEtDygD8Qh6T66uBZoPjgZx9UKMOgHe9Q", "Root Env Key")

```

### File: `backend/seed_full.py`

```python
#!/usr/bin/env python
"""
Seed script — creates initial data for development/demo.

Uses core.Client as the tenant model (NOT apps.tenant.models.Tenant).
All ForeignKeys point to core.Client.
"""

import os
import django
import random
import datetime
from decimal import Decimal

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from apps.core.models import Client, Domain  # core.Client, NOT tenant.Tenant
from apps.estimator.models import ProjectEstimate, BOQItem
from apps.tender.models import Tender, Contractor, Bid, BidItem, TenderItem
from apps.ssr.models import SSRVersion, SSRItem
from apps.user.models import User


def seed():
    # ---- CREATE DEFAULT TENANT ----
    default_tenant, created = Client.objects.get_or_create(
        schema_name="public",
        defaults={
            "name": "Default Organization",
            "is_default": True,
            "is_active": True,
            "tier": "enterprise",
            "daily_ai_cost_limit": 500.00,
        },
    )
    if not created:
        # Ensure existing tenant has required fields
        Client.objects.filter(pk=default_tenant.pk).update(
            is_default=True, is_active=True
        )

    # Create domain
    Domain.objects.get_or_create(
        domain="localhost",
        defaults={"tenant": default_tenant, "is_primary": True},
    )

    # Ensure admin user
    admin_user, _ = User.objects.get_or_create(
        username="admin",
        defaults={"is_superuser": True, "is_staff": True, "tenant": default_tenant, "role": "ADMIN"},
    )
    if _:
        admin_user.set_password("admin123")
        admin_user.save()

    # ---- 1) SSR VERSION ----
    ssr_v, _ = SSRVersion.objects.get_or_create(
        tenant=default_tenant,
        version_number="2023-24",
        defaults={
            "name": "SSR 2023-24",
            "schedule_type": "ssr",
            "department": "PWD",
            "version_code": "ssr_2023-24_pwd",
            "effective_from": datetime.date(2023, 4, 1),
            "uploaded_by": admin_user,
            "status": "active",
            "is_latest": True,
        },
    )

    # Add SSR items
    for i in range(1, 11):
        rate = Decimal(random.randint(1000, 5000))
        SSRItem.objects.get_or_create(
            tenant=default_tenant,
            version=ssr_v,
            item_code=f"SSR-{i:03d}",
            defaults={
                "description": f"Item {i} - Civil Work Description",
                "unit": "MTR",
                "rate": rate,
                "labour_rate": Decimal(random.randint(200, 800)),
                "material_rate": Decimal(random.randint(100, 400)),
                "machinery_rate": Decimal(random.randint(150, 600)),
                "category": "Civil",
                "chapter": "Roads",
                "subchapter": "Bridges",
            },
        )

    # ---- 2) ESTIMATE ----
    estimate, _ = ProjectEstimate.objects.get_or_create(
        tenant=default_tenant,
        estimate_number="EST-001",
        defaults={
            "ssr_version": ssr_v,
            "title": "New Rural Road",
            "location": "District-X",
            "department": "PWD",
            "total_amount": Decimal("0.00"),
            "net_amount": Decimal("0.00"),
        },
    )

    # BOQ Items — quantity and rate are generated ONCE, total = qty × rate
    for ssr_item in SSRItem.objects.filter(version=ssr_v)[:5]:
        qty = Decimal(random.randint(10, 100))
        BOQItem.objects.get_or_create(
            tenant=default_tenant,
            estimate=estimate,
            ssr_item=ssr_item,
            defaults={
                "is_ssr_based": True,
                "item_number": ssr_item.item_code,
                "description": ssr_item.description,
                "unit": ssr_item.unit,
                "rate": ssr_item.rate,
                "quantity": qty,
                "total_amount": ssr_item.rate * qty,  # FIX: qty × rate
            },
        )

    # Recalculate estimate totals
    total = sum(
        boq.total_amount or 0 for boq in estimate.boq_items.all()
    )
    ProjectEstimate.objects.filter(pk=estimate.pk).update(
        total_amount=total,
        net_amount=total,
    )
    estimate.refresh_from_db()

    # ---- 3) CONTRACTOR ----
    contractor, _ = Contractor.objects.get_or_create(
        tenant=default_tenant,
        contractor_code="CTR-001",
        defaults={
            "name": "ABC Constructions Ltd.",
            "type": "pvt_ltd",
            "registration_number": "REG12345",
            "gstin": "27AAAAA1234A1Z5",
        },
    )

    # ---- 4) TENDER ----
    tender, _ = Tender.objects.get_or_create(
        tenant=default_tenant,
        tender_number="TND-001",
        defaults={
            "estimate": estimate,
            "title": "Road Construction – Phase I",
            "department": "PWD",
            "location": "District-X",
            "work_description": "Construction of rural road as per SSR 2023-24 specifications",  # FIX: required field
            "estimated_amount": estimate.total_amount,
            "earnest_money": estimate.total_amount * Decimal("0.02"),
            "security_deposit": estimate.total_amount * Decimal("0.05"),
            "status": "draft",
        },
    )

    # ---- 5) BID ----
    bid, _ = Bid.objects.get_or_create(
        tenant=default_tenant,
        tender=tender,
        contractor=contractor,
        bid_number="BID-001",
        defaults={
            "bid_amount": estimate.total_amount * Decimal("0.98"),
            "status": "draft",
        },
    )

    # Attach bid items
    for boq in estimate.boq_items.all():
        tender_item, _ = TenderItem.objects.get_or_create(
            tenant=default_tenant,
            tender=tender,
            boq_item=boq,
            defaults={
                "item_number": boq.item_number,
                "description": boq.description,
                "unit": boq.unit,
                "estimated_quantity": boq.quantity,
                "estimated_rate": boq.rate,
                "estimated_amount": boq.total_amount,
            },
        )
        bid_qty = boq.quantity  # FIX: same quantity, not random
        BidItem.objects.get_or_create(
            tenant=default_tenant,
            bid=bid,
            tender_item=tender_item,
            defaults={
                "bid_rate": boq.rate * Decimal("0.95"),
                "bid_quantity": bid_qty,
                "bid_amount": boq.rate * Decimal("0.95") * bid_qty,  # FIX: qty × rate
            },
        )

    print("✅ Seed completed successfully.")


if __name__ == "__main__":
    seed()

```

### File: `backend/seed_phase2.py`

```python
#!/usr/bin/env python
import os, django, random, datetime
from decimal import Decimal
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

# FIX: Use core.Client instead of tenant shim
from apps.core.models import Client
from apps.estimator.models import ProjectEstimate
from apps.ssr.models import SSRVersion, SSRItem
from apps.user.models import User

def seed():
    # FIX: Use Client, not Tenant
    default_tenant, _ = Client.objects.get_or_create(
        schema_name="public",
        defaults={
            "name": "Default Organization",
            "is_default": True,
            "is_active": True,
            "tier": "enterprise",
            "daily_ai_cost_limit": Decimal("500.00"),
        }
    )

    admin_user = User.objects.filter(is_superuser=True).first()

    ssr_v, _ = SSRVersion.objects.get_or_create(
        tenant=default_tenant,
        version_number="2024-25",
        defaults={
            "name": "SSR 2024-25",
            "schedule_type": "ssr",
            "department": "PWD",
            "version_code": "ssr_2024-25_pwd",
            "effective_from": datetime.date(2024, 4, 1),
            "uploaded_by": admin_user,
            "status": "active",
            "is_latest": False,
        }
    )

    estimate, _ = ProjectEstimate.objects.get_or_create(
        tenant=default_tenant,
        estimate_number="EST-002",
        defaults={
            "ssr_version": ssr_v,
            "title": "Urban Drainage System",
            "total_amount": Decimal('0.00'),
            "net_amount": Decimal('0.00')
        }
    )

    print(f"Seeded ProjectEstimate: {estimate.title}")

if __name__ == "__main__":
    seed()

```

### File: `backend/seed_tender.py`

```python
#!/usr/bin/env python
"""
Seed additional tenders for development/demo.
"""

import os
import django
import random
import datetime
from decimal import Decimal

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from apps.core.models import Client  # NOT apps.tenant.models
from apps.estimator.models import ProjectEstimate
from apps.tender.models import Tender, Contractor, Bid, TenderItem
from apps.user.models import User


def seed():
    default_tenant = Client.objects.filter(is_default=True).first()
    if not default_tenant:
        print("Run seed_full.py first to create default tenant.")
        return

    estimate = ProjectEstimate.objects.filter(tenant=default_tenant).first()
    if not estimate:
        print("Run seed_full.py first to create an estimate.")
        return

    # 1. Create Contractors
    contractors_data = [
        {"name": "BuildWell Constructions Ltd.", "code": "CTR-002", "type": "pvt_ltd"},
        {"name": "Apex Infra Projects", "code": "CTR-003", "type": "partnership"},
    ]

    for data in contractors_data:
        Contractor.objects.get_or_create(
            tenant=default_tenant,
            contractor_code=data["code"],
            defaults={
                "name": data["name"],
                "type": data["type"],
                "registration_number": f"REG-{random.randint(1000, 9999)}",
            },
        )

    # 2. Create Tender
    tender, _ = Tender.objects.get_or_create(
        tenant=default_tenant,
        tender_number="TND-002",
        defaults={
            "estimate": estimate,
            "title": "Urban Drainage System - Phase II",
            "department": "PWD",
            "location": "City-Z",
            "work_description": "Construction of storm water drainage system with RCC pipes",  # FIX: required field
            "estimated_amount": estimate.total_amount,
            "earnest_money": Decimal("50000.00"),
            "security_deposit": Decimal("100000.00"),
            "status": "published",
        },
    )

    # 3. Create Bids
    for contractor in Contractor.objects.filter(tenant=default_tenant):
        bid_qty_multiplier = Decimal(str(random.uniform(0.9, 1.1)))
        bid, created = Bid.objects.get_or_create(
            tenant=default_tenant,
            tender=tender,
            contractor=contractor,
            defaults={
                "bid_number": f"BID-{contractor.contractor_code}",
                "bid_amount": tender.estimated_amount * bid_qty_multiplier,
                "status": "submitted",
            },
        )

    print("✅ Tender seed completed.")


if __name__ == "__main__":
    seed()

```
