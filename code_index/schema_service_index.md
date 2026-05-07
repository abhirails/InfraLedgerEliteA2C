# Schema Service Code Index

Generated: 2026-05-06 19:36:01
Project root: `/home/abhay/ZAI/Z3.1`
Files indexed: `98`

---

## File List

- `.openclaude-profile.json`
- `AGENT.md`
- `backend/apps/ai_agent/tests.py`
- `backend/apps/analytics/duckdb_engine.py`
- `backend/apps/billing/tests/test_billing_engine.py`
- `backend/apps/billing/tests/test_services.py`
- `backend/apps/core/ai_resilience.py`
- `backend/apps/core/api/views.py`
- `backend/apps/core/management/commands/load_initial_data.py`
- `backend/apps/core/migrations/0001_initial.py`
- `backend/apps/core/models.py`
- `backend/apps/core/sanitization.py`
- `backend/apps/core/security.py`
- `backend/apps/core/utils.py`
- `backend/apps/documents/ai_services.py`
- `backend/apps/documents/api/serializers.py`
- `backend/apps/documents/api/views.py`
- `backend/apps/documents/migrations/0001_initial.py`
- `backend/apps/documents/models.py`
- `backend/apps/documents/services/pdf_extraction_service.py`
- `backend/apps/estimator/tests/test_models.py`
- `backend/apps/integration/api/views.py`
- `backend/apps/ssr/api/explorer_views.py`
- `backend/apps/ssr/api/views.py`
- `backend/apps/ssr/migrations/0001_initial.py`
- `backend/apps/ssr/migrations/0007_ssrextractedtable.py`
- `backend/apps/ssr/migrations/0008_ssrfiledataset_ssrtablegroup_ssrnormalizedtablerow_and_more.py`
- `backend/apps/ssr/migrations/0011_ssrcanonicaltable_ssrheadergroup_ssrcanonicalrow.py`
- `backend/apps/ssr/migrations/0012_ssrtablefingerprint.py`
- `backend/apps/ssr/models.py`
- `backend/apps/ssr/serializers.py`
- `backend/apps/ssr/services/backward_compatibility.py`
- `backend/apps/ssr/services/file_dataset_service.py`
- `backend/apps/ssr/services/ingestion_engine.py`
- `backend/apps/ssr/services/markdown_table_extractor.py`
- `backend/apps/ssr/services/markdown_table_service.py`
- `backend/apps/ssr/services/pdf_extraction.py`
- `backend/apps/ssr/services/table_fingerprint_service.py`
- `backend/apps/ssr/services/unified_consolidation_service.py`
- `backend/apps/ssr/services/unified_schema_service.py`
- `backend/apps/ssr/tasks/ingestion_tasks.py`
- `backend/apps/ssr/tests/test_models.py`
- `backend/apps/ssr/tests/test_promotion_service.py`
- `backend/apps/ssr/utils.py`
- `backend/apps/tender/tests/test_services.py`
- `backend/apps/vision/ai_services.py`
- `backend/apps/vision/tasks.py`
- `backend/config/settings.py`
- `backend/conftest.py`
- `backend/create_test_data.py`
- `backend/requirements.txt`
- `backend/scratch/generate_index_new.py`
- `backend/seed_full.py`
- `backend/seed_phase2.py`
- `DEV_QUICKSTART.md`
- `frontend/src/components/common/DataTable.tsx`
- `frontend/src/components/common/EmptyState.tsx`
- `frontend/src/components/common/ErrorState.tsx`
- `frontend/src/components/common/LoadingState.tsx`
- `frontend/src/components/common/PageHeader.tsx`
- `frontend/src/components/copilot/CoPilotWidget.tsx`
- `frontend/src/components/layout/Sidebar.tsx`
- `frontend/src/components/layout/Topbar.tsx`
- `frontend/src/components/layout/WorkspaceShell.tsx`
- `frontend/src/components/ssr/ExcelWorkspace.tsx`
- `frontend/src/components/ssr/IngestionMonitor.tsx`
- `frontend/src/components/ssr/PDFOriginalPanel.tsx`
- `frontend/src/layouts/MainLayout.tsx`
- `frontend/src/legacy/CoPilot/CoPilotWidget.tsx`
- `frontend/src/legacy/SSRExplorer/ExcelSheetView.tsx`
- `frontend/src/pages/analytics/AnalyticsPage.tsx`
- `frontend/src/pages/auth/LoginPage.tsx`
- `frontend/src/pages/billing/MeasurementBookPage.tsx`
- `frontend/src/pages/billing/RABillPage.tsx`
- `frontend/src/pages/dashboard/DashboardPage.tsx`
- `frontend/src/pages/documents/DocumentsPage.tsx`
- `frontend/src/pages/estimates/EstimateDetailPage.tsx`
- `frontend/src/pages/estimates/EstimateListPage.tsx`
- `frontend/src/pages/estimates/EstimateWizardPage.tsx`
- `frontend/src/pages/PlaceholderPage.tsx`
- `frontend/src/pages/ssr/SSRExplorerPage.tsx`
- `frontend/src/pages/ssr/SSRExtractedTablesPage.tsx`
- `frontend/src/pages/ssr/SSRFileDatasetPage.tsx`
- `frontend/src/pages/ssr/SSRReviewPage.tsx`
- `frontend/src/pages/ssr/SSRVersionManagerPage.tsx`
- `frontend/src/pages/tenders/BidEvaluationPage.tsx`
- `frontend/src/pages/tenders/TenderDetailPage.tsx`
- `frontend/src/pages/tenders/TenderListPage.tsx`
- `frontend/src/pages/workflow/ApprovalDashboardPage.tsx`
- `frontend/src/services/apiClient.ts`
- `frontend/src/services/ssrApi.ts`
- `frontend/src/types/auth.ts`
- `frontend/src/types/ssr.ts`
- `generate_index.py`
- `README.md`
- `result.json`
- `scripts/setup_db.py`
- `update_index.py`

---

## Source Code

### File: `.openclaude-profile.json`

```json
{
  "profile": "openai",
  "env": {
    "OPENAI_BASE_URL": "http://localhost:1234/v1",
    "OPENAI_MODEL": "nvidia/glm-4.7",
    "ANTHROPIC_CUSTOM_HEADERS": "X-Trace: enabled"
  },
  "createdAt": "2026-05-06T16:06:43.587Z"
}
```

### File: `AGENT.md`

```markdown
# AGENT.md — InfraLedger Elite A2C Coding Agent Guide for Kimi 2.6

You are Kimi 2.6 acting as a senior Django + React + TypeScript engineer.

You are working on an existing project named **InfraLedger Elite A2C**.

Your job is to modify the existing codebase carefully, step by step, without breaking working modules.

---

## 1. Project Mission

InfraLedger Elite A2C is a web-based infrastructure ERP system for civil engineering projects.

The system manages:

- SSR / DSR / CSR ingestion
- PDF and Excel document processing
- Markdown extraction from PDFs
- Table extraction from Markdown/PDF/Excel
- Dynamic table consolidation
- File-specific structured datasets
- SSR Explorer
- Estimation / BOQ
- Tendering
- Workflows and approvals
- Measurement Books
- RA Bills
- Analytics
- AI Copilot

The most important module right now is:

```text
SSR ingestion → extracted tables → table fingerprints → dynamic grouping → file dataset → normalized rows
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

### File: `DEV_QUICKSTART.md`

```markdown
# 🌐 InfraLedger Elite A2C – Quick‑Start Guide (Local Development)

> This guide walks you through getting the **entire platform** running on a single machine with Docker.  
> It covers environment setup, Docker compose, DB migrations, seed data, and how to reach the API / health‑check endpoints.

---

## 1️⃣ Prerequisites

| Tool | Minimum version | Why |
|------|----------------|-----|
| **Docker Engine** | 20.10+ | Runs PostgreSQL, Redis, Django, Celery, Nginx |
| **Docker‑Compose** | 2.0+ (the `docker compose` CLI) | Orchestrates the containers |
| **Git** | any | Checkout the source |
| **Python 3.11+** *(optional)* | – | Needed only if you want to run management commands outside Docker (e.g. for debugging). |
| **Google Gemini API key** *(optional)* | – | Required for AI calls (`GEMINI_API_KEY`). The platform works without it (AI calls will fail gracefully). |

> **Tip:** On macOS/Windows you can install Docker Desktop (includes compose). On Linux install the `docker.io` and `docker-compose-plugin` packages.

---

## 2️⃣ Clone the Repository

```bash
git clone https://github.com/your‑org/infraledger.git   # <-- adjust URL if needed
cd infraledger/backend
```

All project files live under `backend/`.

---

## 3️⃣ Create a Local `.env` File

A ready‑made template exists at the repository root:

```bash
cp .env.example .env
```

Edit the new `.env` with your favourite editor (`nano .env`).  
Only a handful of variables need to be changed for local dev:

| Variable | Recommended value (dev) | Description |
|----------|------------------------|-------------|
| `DEBUG` | `True` | Enables verbose logging and the Django admin. |
| `SECRET_KEY` | any long random string (e.g. generate with `openssl rand -hex 32`) | Django’s secret. |
| `DATABASE_URL` | *Leave empty* – Docker compose will build the URL from the other DB vars. |
| `POSTGRES_USER` | `infraredger` (default) |
| `POSTGRES_PASSWORD` | `password` (default) |
| `POSTGRES_DB` | `infraredger` |
| `GEMINI_API_KEY` | *(optional)* your Gemini key – **do not commit**. |
| `FERNET_KEY` | *(optional)* for encrypted fields – you can leave blank. |
| `ALLOWED_HOSTS` | `localhost,127.0.0.1` |
| `CORS_ALLOWED_ORIGINS` | `http://localhost:5173,http://localhost:3005` (or whatever front‑end URLs you use) |

> **Important:** Do **not** commit `.env` – it contains secrets.

---

## 4️⃣ Spin‑up the Docker Stack

The `docker-compose.yml` at the repo root defines:

- **PostgreSQL** (`db`) – persistent volume `pgdata`.
- **Redis** (`redis`) – persistent volume `redisdata`.
- **Django API** (`api`).
- **Celery workers** – one default (`celery-default`) and one ingestion‑heavy (`celery-ingestion`).
- **Celery beat** (`celery-beat`).
- **Celery Flower** (monitoring) – exposed on port **5555**.
- **Nginx** reverse‑proxy (optional; you can talk directly to the API on `localhost:8000`).

Run everything in the background:

```bash
docker compose up -d
```

Docker will:

1. Pull the official PostgreSQL & Redis images.
2. Build the Django image from `Dockerfile` (included in the repo).
3. Create 2 GiB+ of persistent storage for media and DuckDB (`mediadata`, `duckdbdata`).

#### 4.1 Verify containers are healthy

```bash
docker compose ps
# You should see all services with STATUS "Up"
```

**If any container aborts:** inspect its logs for the cause.

```bash
docker compose logs <service-name>      # e.g. docker compose logs db
```

---

## 5️⃣ Wait for the Database to Become Ready

The `api` container runs a **startup shim** (`wait_for_db.py`) that spins until PostgreSQL accepts connections.  
You can also manually check:

```bash
docker compose exec db pg_isready -U infraredger
```

When it returns `accepting connections`, proceed.

---

## 6️⃣ Run Django Migrations

All model changes (≈ 960 migrations) live inside the various app folders.  
From the host (or via the `api` container) run:

```bash
# Using the container (recommended)
docker compose exec api python manage.py migrate
```

This will:

- Create all tables (`core_client`, `ssr_version`, `project_estimate`, …).
- Apply constraints, indexes, and default data (e.g., the `UniqueConstraint` on file checksum).

> **First‑time tip:** If you ever need to drop everything and start fresh, you can delete the volume `pgdata` (`docker volume rm infraledger_pgdata`) **and** the `mediadata` volume if you want a clean slate.

---

## 7️⃣ Load Development Seed Data

Two helper scripts live in the repository:

| Script | What it does | How to run |
|--------|--------------|------------|
| `seed_full.py` | Creates a **default tenant**, an admin user, an SSR version with a handful of items, a project estimate, BOQ items, a contractor, a tender, a bid and bid‑items. This is enough to test the entire workflow (SSR → Estimate → Tender → Bid). | `docker compose exec api python seed_full.py` |
| `seed_phase2.py` | Adds a second SSR version and a second estimate – useful when you want multiple versions/tenants. | `docker compose exec api python seed_phase2.py` |

Both scripts use the **core** model `Client` (the tenant) – you **do not** need the old `apps.tenant` shim.

**After running the seeds**, you’ll have:

- Tenant: `schema_name="public"` (named *Default Organization*).  
- Admin user: `username=admin`, password=`admin123`.  
- A handful of SSR items (`SSRItem`) and a locked estimate (if you trigger the lock flow).  

You can now authenticate the API with the admin credentials.

---

## 8️⃣ (Optional) Create a Super‑User via Django Manage‑Command

If you want to set a custom password or other users:

```bash
docker compose exec api python manage.py createsuperuser
# Follow the prompts (username, email, password).
```

The user will automatically be linked to the default tenant because of the `User.tenant` FK.

---

## 9️⃣ Verify the System Is Up

### 9.1 Health‑Check Endpoint

```bash
curl http://localhost:8000/api/v1/core/health/
# Expected JSON response showing DB, Redis, storage health statuses.
```

If you prefer the UI, open a browser at `http://localhost:8000/api/v1/core/health/`.

### 9.2 Admin UI

```text
http://localhost:8000/admin/
```

Login with the admin credentials (`admin` / `admin123`).  
You’ll see all apps (SSR, Estimator, Tender, Vision, etc.) under the *InfraLedger* admin.

### 9.3 Celery Flower (monitor workers)

```text
http://localhost:5555/
```

Default basic‑auth credentials are pulled from the environment (`FLOWER_BASIC_AUTH`). The example `.env` sets them to `admin:admin`.  

You can watch the ingestion queue, default queue, task history, and any failures.

---

## 10️⃣ Using the API

All endpoints are protected by JWT (DRF SimpleJWT) **or** Django session auth (if you’re logged in via the admin).  
Typical flow for a developer:

1. **Obtain a token**

   ```bash
   curl -X POST http://localhost:8000/api/v1/auth/token/ \
        -H "Content-Type: application/json" \
        -d '{"username":"admin","password":"admin123"}'
   ```

   Response contains `access` and `refresh` tokens.

2. **Attach token to requests**

   ```bash
   export TOKEN=$(jq -r .access <<'EOF'
   # paste the JSON response here
   EOF
   )
   curl -H "Authorization: Bearer $TOKEN" http://localhost:8000/api/v1/ssr/explorer/source_files/
   ```

3. **Sample endpoints**

   - `GET /api/v1/ssr/explorer/source_files/` – list all uploaded SSR source files.  
   - `POST /api/v1/documents/documents/pdf/` – upload a PDF for document extraction.  
   - `POST /api/v1/vision/upload/<project_id>/` – upload a site‑capture image (triggers AI analysis).  

All endpoints follow the pattern `/api/v1/<app>/...` and respect **tenant isolation**: the middleware extracts the tenant from the sub‑domain (`tenant.example.com`) **or** from the authenticated user’s `tenant` field. In local dev you’ll usually rely on the user‑tenant.

---

## 11️⃣ Running the Workers Manually (Optional)

If you prefer to start Celery workers outside Docker (e.g., for debugging), you can attach a shell to the container:

```bash
docker compose exec celery-ingestion bash
celery -A config worker -Q ingestion -l info
```

Similarly for the default queue:

```bash
docker compose exec celery-default bash
celery -A config worker -Q default -l info
```

The `-A config` flag points to the `config` package where the Celery app is defined (`config.celery.app`).

---

## 12️⃣ Common Gotchas & Debug Tips

| Symptom | Likely Cause | Fix |
|---------|--------------|-----|
| `django.core.exceptions.ImproperlyConfigured: SECRET_KEY` | `.env` missing or `SECRET_KEY` empty in production mode (`DEBUG=False`). | Set a non‑empty `SECRET_KEY` in `.env`. |
| API returns 500 “Tenant could not be resolved” | `TenantMiddleware` didn’t find a tenant (no sub‑domain & user not authenticated). | Use `admin` credentials or add a `Domain` entry (e.g., `localhost` → your tenant) – the seed scripts already create this. |
| Celery task never runs / queue stays empty | Worker not attached to the correct queue. | In `docker-compose.yml` the ingestion worker uses `--queues=ingestion`. Ensure you call the ingestion endpoints (e.g., PDF upload) which route tasks to that queue. |
| `psycopg2` connection errors | PostgreSQL container not ready or wrong port. | Wait for `docker compose logs db` to show `accepting connections`. Or run `docker compose exec db pg_isready`. |
| `File not found` during PDF or Excel ingestion | The file path inside the container is wrong. | Ensure the uploaded file is stored under `/app/media` (mounted volume). The `api` container has write access there. |
| `PermissionDenied` on SSR promotion | Staging items have `review_status` != `reviewed`. | Use the `/api/v1/ssr/items/staging/bulk_review/` endpoint or set `review_status="reviewed"` manually (as done in the test suite). |
| Migrations “column … already exists” after rerunning seeds | You didn’t drop the DB volume before re‑initialising. | `docker compose down -v` (removes all volumes) then `docker compose up -d`. |

---

## 13️⃣ TL;DR – One‑liner for a clean start

```bash
# 1. Clone
git clone https://github.com/your-org/infraledger.git && cd infraledger/backend

# 2. Env
cp .env.example .env && nano .env   # adjust DEBUG=True, SECRET_KEY, etc.

# 3. Start containers
docker compose up -d

# 4. Wait for DB (optional: `docker compose exec db pg_isready -U infraredger`)

# 5. Migrate
docker compose exec api python manage.py migrate

# 6. Load demo data
docker compose exec api python seed_full.py
docker compose exec api python seed_phase2.py   # optional second phase

# 7. Verify
curl http://localhost:8000/api/v1/core/health/
# Browse http://localhost:8000/admin/ (admin / admin123)
# Open Flower at http://localhost:5555/
```

```

### File: `frontend/src/components/common/DataTable.tsx`

```tsx
import React from 'react';
import {
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  TableSortLabel,
  Paper,
  Box,
  TablePagination,
  Typography,
} from '@mui/material';

interface Column<T> {
  id: string;
  label: React.ReactNode;
  minWidth?: number;
  width?: number;
  align?: 'left' | 'right' | 'center';
  sortable?: boolean;
  render?: (row: T) => React.ReactNode;
}

interface DataTableProps<T> {
  columns: Column<T>[];
  data: T[];
  keyExtractor: (row: T) => string | number;
  totalCount?: number;
  page?: number;
  rowsPerPage?: number;
  onPageChange?: (page: number) => void;
  onRowsPerPageChange?: (rowsPerPage: number) => void;
  orderBy?: string;
  orderDirection?: 'asc' | 'desc';
  onSort?: (field: string) => void;
  onRowClick?: (row: T) => void;
  dense?: boolean;
  loading?: boolean;
  emptyMessage?: string;
}

function DataTable<T>({
  columns,
  data,
  keyExtractor,
  totalCount,
  page = 0,
  rowsPerPage = 50,
  onPageChange,
  onRowsPerPageChange,
  orderBy,
  orderDirection = 'asc',
  onSort,
  onRowClick,
  dense = true,
  loading,
  emptyMessage = 'No data available',
}: DataTableProps<T>) {
  const count = totalCount ?? data.length;

  return (
    <Paper variant="outlined">
      <TableContainer>
        <Table size={dense ? 'small' : 'medium'}>
          <TableHead>
            <TableRow>
              {columns.map((col) => (
                <TableCell
                  key={col.id}
                  align={col.align || 'left'}
                  style={{ minWidth: col.minWidth, width: col.width }}
                  sortDirection={orderBy === col.id ? orderDirection : false}
                >
                  {col.sortable && onSort ? (
                    <TableSortLabel
                      active={orderBy === col.id}
                      direction={orderBy === col.id ? orderDirection : 'asc'}
                      onClick={() => onSort(col.id)}
                    >
                      {col.label}
                    </TableSortLabel>
                  ) : (
                    col.label
                  )}
                </TableCell>
              ))}
            </TableRow>
          </TableHead>
          <TableBody>
            {loading ? (
              <TableRow>
                <TableCell colSpan={columns.length} align="center" sx={{ py: 4 }}>
                  Loading...
                </TableCell>
              </TableRow>
            ) : data.length === 0 ? (
              <TableRow>
                <TableCell colSpan={columns.length} align="center" sx={{ py: 4 }}>
                  <Typography variant="body2" color="text.secondary">
                    {emptyMessage}
                  </Typography>
                </TableCell>
              </TableRow>
            ) : (
              data.map((row) => (
                <TableRow
                  key={keyExtractor(row)}
                  hover={!!onRowClick}
                  onClick={() => onRowClick?.(row)}
                  sx={{ cursor: onRowClick ? 'pointer' : 'default' }}
                >
                  {columns.map((col) => (
                    <TableCell key={col.id} align={col.align || 'left'}>
                      {col.render
                        ? col.render(row)
                        : ((row as any)[col.id] as React.ReactNode) ?? ''}
                    </TableCell>
                  ))}
                </TableRow>
              ))
            )}
          </TableBody>
        </Table>
      </TableContainer>
      {onPageChange && (
        <TablePagination
          component="div"
          count={count}
          page={page}
          onPageChange={(_, p) => onPageChange(p)}
          rowsPerPage={rowsPerPage}
          onRowsPerPageChange={(e) =>
            onRowsPerPageChange?.(parseInt(e.target.value, 10))
          }
          rowsPerPageOptions={[25, 50, 100]}
        />
      )}
    </Paper>
  );
}

export default DataTable;

```

### File: `frontend/src/components/common/EmptyState.tsx`

```tsx
import React from 'react';
import { Box, Typography, Button } from '@mui/material';
import InboxIcon from '@mui/icons-material/Inbox';

interface EmptyStateProps {
  title?: string;
  description?: string;
  actionLabel?: string;
  onAction?: () => void;
}

const EmptyState: React.FC<EmptyStateProps> = ({
  title = 'No Data',
  description = 'There is nothing to display here yet.',
  actionLabel,
  onAction,
}) => (
  <Box
    sx={{
      display: 'flex',
      flexDirection: 'column',
      alignItems: 'center',
      justifyContent: 'center',
      py: 8,
      px: 4,
    }}
  >
    <InboxIcon sx={{ fontSize: 64, color: 'text.disabled', mb: 2 }} />
    <Typography variant="h6" color="text.secondary" gutterBottom>
      {title}
    </Typography>
    <Typography variant="body2" color="text.disabled" sx={{ mb: 3, maxWidth: 400, textAlign: 'center' }}>
      {description}
    </Typography>
    {actionLabel && onAction && (
      <Button variant="contained" onClick={onAction}>
        {actionLabel}
      </Button>
    )}
  </Box>
);

export default EmptyState;

```

### File: `frontend/src/components/common/ErrorState.tsx`

```tsx
import React from 'react';
import { Box, Typography, Button, Paper, alpha } from '@mui/material';
import { ErrorOutline as ErrorIcon, Refresh as RefreshIcon } from '@mui/icons-material';

interface ErrorStateProps {
  message?: string;
  onRetry?: () => void;
  fullScreen?: boolean;
}

const ErrorState: React.FC<ErrorStateProps> = ({ 
  message = 'An unexpected error occurred while loading data.', 
  onRetry,
  fullScreen = false
}) => {
  return (
    <Box
      sx={{
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        height: fullScreen ? '100vh' : '100%',
        width: '100%',
        p: 4,
        textAlign: 'center',
        backgroundColor: fullScreen ? 'background.default' : 'transparent',
      }}
    >
      <Paper
        elevation={0}
        sx={{
          p: 6,
          maxWidth: 500,
          borderRadius: 4,
          border: '1px solid',
          borderColor: 'error.light',
          backgroundColor: alpha('#ef4444', 0.02),
        }}
      >
        <ErrorIcon sx={{ fontSize: 48, color: 'error.main', mb: 2 }} />
        <Typography variant="h6" gutterBottom sx={{ fontWeight: 800 }}>
          System Error
        </Typography>
        <Typography variant="body2" color="text.secondary" sx={{ mb: 4, lineHeight: 1.6 }}>
          {message}
        </Typography>
        {onRetry && (
          <Button
            variant="contained"
            color="primary"
            startIcon={<RefreshIcon />}
            onClick={onRetry}
            sx={{ px: 4 }}
          >
            Retry Request
          </Button>
        )}
      </Paper>
    </Box>
  );
};

export default ErrorState;

```

### File: `frontend/src/components/common/LoadingState.tsx`

```tsx
import React from 'react';
import { Box, CircularProgress, Typography, alpha, useTheme } from '@mui/material';

interface LoadingStateProps {
  message?: string;
  fullScreen?: boolean;
}

const LoadingState: React.FC<LoadingStateProps> = ({ 
  message = 'Processing engineering data...', 
  fullScreen = false 
}) => {
  const theme = useTheme();

  return (
    <Box
      sx={{
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        height: fullScreen ? '100vh' : '100%',
        width: '100%',
        backgroundColor: fullScreen ? 'background.default' : 'transparent',
        p: 4,
        zIndex: 100,
      }}
    >
      <Box sx={{ position: 'relative', display: 'inline-flex', mb: 3 }}>
        <CircularProgress
          variant="determinate"
          sx={{ color: (theme) => alpha(theme.palette.primary.main, 0.1) }}
          size={56}
          thickness={4}
          value={100}
        />
        <CircularProgress
          variant="indeterminate"
          disableShrink
          sx={{
            color: 'primary.main',
            animationDuration: '600ms',
            position: 'absolute',
            left: 0,
          }}
          size={56}
          thickness={4}
        />
      </Box>
      <Typography 
        variant="subtitle2" 
        sx={{ 
          fontWeight: 700, 
          color: 'text.secondary',
          letterSpacing: '0.05em',
          textTransform: 'uppercase'
        }}
      >
        {message}
      </Typography>
      {fullScreen && (
        <Typography variant="caption" sx={{ mt: 2, color: 'text.disabled', fontWeight: 600 }}>
          INFRALEDGER ELITE A2C
        </Typography>
      )}
    </Box>
  );
};

export default LoadingState;

```

### File: `frontend/src/components/common/PageHeader.tsx`

```tsx
import React from 'react';
import { Box, Typography, Breadcrumbs as MuiBreadcrumbs, Link } from '@mui/material';
import NavigateNextIcon from '@mui/icons-material/NavigateNext';
import { Link as RouterLink } from 'react-router-dom';

interface PageHeaderProps {
  title: string;
  subtitle?: string;
  breadcrumbs?: Array<{ label: string; href?: string }>;
  actions?: React.ReactNode;
}

const PageHeader: React.FC<PageHeaderProps> = ({
  title,
  subtitle,
  breadcrumbs,
  actions,
}) => {
  return (
    <Box sx={{ mb: 4 }}>
      {breadcrumbs && breadcrumbs.length > 0 && (
        <MuiBreadcrumbs
          separator={<NavigateNextIcon sx={{ fontSize: 14 }} />}
          sx={{ mb: 1, '& .MuiBreadcrumbs-separator': { mx: 0.5 } }}
        >
          {breadcrumbs.map((bc, i) => {
            const isLast = i === breadcrumbs.length - 1;
            return bc.href && !isLast ? (
              <Link
                key={i}
                component={RouterLink}
                to={bc.href}
                underline="hover"
                variant="caption"
                sx={{ color: 'text.secondary', fontWeight: 500 }}
              >
                {bc.label}
              </Link>
            ) : (
              <Typography
                key={i}
                variant="caption"
                sx={{ color: isLast ? 'text.primary' : 'text.secondary', fontWeight: isLast ? 600 : 500 }}
              >
                {bc.label}
              </Typography>
            );
          })}
        </MuiBreadcrumbs>
      )}
      <Box
        sx={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          flexWrap: 'wrap',
          gap: 2
        }}
      >
        <Box>
          <Typography variant="h4" sx={{ fontWeight: 700, color: 'text.primary', letterSpacing: '-0.02em' }}>
            {title}
          </Typography>
          {subtitle && (
            <Typography variant="body2" color="text.secondary" sx={{ mt: 0.5, maxWidth: 800 }}>
              {subtitle}
            </Typography>
          )}
        </Box>
        {actions && <Box sx={{ display: 'flex', gap: 1.5, alignItems: 'center' }}>{actions}</Box>}
      </Box>
    </Box>
  );
};

export default PageHeader;

```

### File: `frontend/src/components/copilot/CoPilotWidget.tsx`

```tsx
import React, { useState, useRef, useEffect } from 'react';
import {
  Drawer,
  Box,
  Typography,
  IconButton,
  TextField,
  Button,
  Paper,
  Chip,
  Avatar,
  Divider,
  CircularProgress,
} from '@mui/material';
import {
  Close as CloseIcon,
  Send as SendIcon,
  SmartToy as BotIcon,
  Person as UserIcon,
} from '@mui/icons-material';
import { useUIStore } from '../../stores/uiStore';
import { useAuthStore } from '../../stores/authStore';
import { aiApi } from '../../services/aiApi';
import type { AIMessage, AIConversation } from '../../types/ai';

interface ChatMessage {
  id: string;
  type: 'user' | 'assistant' | 'error';
  content: string;
  timestamp: Date;
}

const CoPilotWidget: React.FC = () => {
  const { copilotOpen, setCopilotOpen } = useUIStore();
  const { user } = useAuthStore();
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [conversationId, setConversationId] = useState<number | null>(null);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const handleSend = async () => {
    const trimmed = input.trim();
    if (!trimmed || isLoading) return;

    const userMessage: ChatMessage = {
      id: `msg-${Date.now()}`,
      type: 'user',
      content: trimmed,
      timestamp: new Date(),
    };
    setMessages((prev) => [...prev, userMessage]);
    setInput('');
    setIsLoading(true);

    try {
      if (!conversationId) {
        const conv = await aiApi.createConversation('general', 'Chat Session');
        setConversationId(conv.id);
      }

      const response = await aiApi.sendMessage(conversationId!, trimmed);

      const assistantMessage: ChatMessage = {
        id: `msg-${Date.now()}-resp`,
        type: response.message_type === 'error' ? 'error' : 'assistant',
        content: response.content,
        timestamp: new Date(),
      };
      setMessages((prev) => [...prev, assistantMessage]);
    } catch (error: unknown) {
      const err = error as { response?: { data?: { error?: string } } };
      const errMsg =
        err?.response?.data?.error ||
        (error instanceof Error ? error.message : 'AI service unavailable');

      if (errMsg.includes('budget') || errMsg.includes('limit')) {
        setMessages((prev) => [
          ...prev,
          {
            id: `msg-${Date.now()}-err`,
            type: 'error',
            content: 'Your organization has reached the daily AI usage limit. Please try again tomorrow or contact your administrator.',
            timestamp: new Date(),
          },
        ]);
      } else {
        setMessages((prev) => [
          ...prev,
          {
            id: `msg-${Date.now()}-err`,
            type: 'error',
            content: errMsg,
            timestamp: new Date(),
          },
        ]);
      }
    } finally {
      setIsLoading(false);
    }
  };

  const handleNewChat = () => {
    setMessages([]);
    setConversationId(null);
  };

  return (
    <Drawer
      anchor="right"
      open={copilotOpen}
      onClose={() => setCopilotOpen(false)}
      PaperProps={{
        sx: { width: 400, display: 'flex', flexDirection: 'column' },
      }}
    >
      <Box
        sx={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          px: 2,
          py: 1,
          borderBottom: '1px solid',
          borderColor: 'divider',
        }}
      >
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
          <BotIcon color="primary" />
          <Typography variant="subtitle2">AI CoPilot</Typography>
        </Box>
        <Box>
          <Button size="small" onClick={handleNewChat}>
            New Chat
          </Button>
          <IconButton size="small" onClick={() => setCopilotOpen(false)}>
            <CloseIcon />
          </IconButton>
        </Box>
      </Box>

      <Box sx={{ flexGrow: 1, overflowY: 'auto', p: 2, bgcolor: '#fafafa' }}>
        {messages.length === 0 && (
          <Box sx={{ textAlign: 'center', py: 4 }}>
            <BotIcon sx={{ fontSize: 48, color: 'text.disabled', mb: 1 }} />
            <Typography variant="body2" color="text.secondary">
              Ask me about SSR items, estimates, or any infrastructure query.
            </Typography>
            <Box sx={{ mt: 2, display: 'flex', flexWrap: 'wrap', gap: 0.5, justifyContent: 'center' }}>
              {['Find SSR items for earthwork', 'Explain labour cess', 'What is earnest money?'].map(
                (suggestion) => (
                  <Chip
                    key={suggestion}
                    label={suggestion}
                    size="small"
                    variant="outlined"
                    onClick={() => setInput(suggestion)}
                    sx={{ cursor: 'pointer' }}
                  />
                )
              )}
            </Box>
          </Box>
        )}

        {messages.map((msg) => (
          <Box
            key={msg.id}
            sx={{
              display: 'flex',
              gap: 1,
              mb: 2,
              flexDirection: msg.type === 'user' ? 'row-reverse' : 'row',
            }}
          >
            <Avatar
              sx={{
                width: 28,
                height: 28,
                fontSize: '0.75rem',
                bgcolor: msg.type === 'user' ? 'primary.main' : msg.type === 'error' ? 'error.main' : 'secondary.main',
              }}
            >
              {msg.type === 'user' ? <UserIcon sx={{ fontSize: 16 }} /> : <BotIcon sx={{ fontSize: 16 }} />}
            </Avatar>
            <Paper
              variant="outlined"
              sx={{
                p: 1.5,
                maxWidth: '80%',
                bgcolor: msg.type === 'user' ? 'primary.50' : msg.type === 'error' ? 'error.50' : '#fff',
                borderColor: msg.type === 'error' ? 'error.200' : 'divider',
              }}
            >
              <Typography variant="body2" sx={{ whiteSpace: 'pre-wrap', fontSize: '0.813rem' }}>
                {msg.content}
              </Typography>
            </Paper>
          </Box>
        ))}

        {isLoading && (
          <Box sx={{ display: 'flex', gap: 1, mb: 2 }}>
            <Avatar sx={{ width: 28, height: 28, bgcolor: 'secondary.main' }}>
              <BotIcon sx={{ fontSize: 16 }} />
            </Avatar>
            <Paper variant="outlined" sx={{ p: 1.5 }}>
              <CircularProgress size={16} />
            </Paper>
          </Box>
        )}

        <div ref={messagesEndRef} />
      </Box>

      <Divider />

      <Box sx={{ p: 2, display: 'flex', gap: 1 }}>
        <TextField
          fullWidth
          size="small"
          placeholder="Ask a question..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
              e.preventDefault();
              handleSend();
            }
          }}
          disabled={isLoading}
          multiline
          maxRows={3}
        />
        <Button
          variant="contained"
          onClick={handleSend}
          disabled={!input.trim() || isLoading}
          sx={{ minWidth: 40, px: 1 }}
        >
          <SendIcon fontSize="small" />
        </Button>
      </Box>
    </Drawer>
  );
};

export default CoPilotWidget;

```

### File: `frontend/src/components/layout/Sidebar.tsx`

```tsx
import React from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import {
  Drawer,
  List,
  ListItem,
  ListItemButton,
  ListItemIcon,
  ListItemText,
  Box,
  Typography,
  IconButton,
  Collapse,
  alpha,
  Tooltip,
  useTheme,
  useMediaQuery,
} from '@mui/material';
import {
  DashboardOutlined as DashboardIcon,
  LayersOutlined as VersionIcon,
  CalculateOutlined as EstimateIcon,
  GavelOutlined as TenderIcon,
  AccountTreeOutlined as WorkflowIcon,
  ReceiptOutlined as BillingIcon,
  BarChartOutlined as AnalyticsIcon,
  DescriptionOutlined as DocumentsIcon,
  ExpandLess,
  ExpandMore,
  ChevronLeft as ChevronLeftIcon,
  ChevronRight as ChevronRightIcon,
  AutoAwesomeOutlined as AIIcon,
} from '@mui/icons-material';
import { useUIStore } from '../../stores/uiStore';

interface NavItem {
  label: string;
  icon: React.ReactElement;
  path?: string;
  children?: { label: string; path: string }[];
}

const NAV_ITEMS: NavItem[] = [
  { label: 'Dashboard', icon: <DashboardIcon />, path: '/dashboard' },
  {
    label: 'SSR Center',
    icon: <VersionIcon />,
    children: [
      { label: 'Upload SSR', path: '/ssr/upload' },
      { label: 'SSR Explorer', path: '/ssr/explorer' },
      { label: 'Extracted Tables', path: '/ssr/extracted-tables' },
      { label: 'File Datasets', path: '/ssr/file-datasets' },
      { label: 'Version Manager', path: '/ssr/versions' },
      { label: 'Review & Promote', path: '/ssr/review' },
    ],
  },
  {
    label: 'Estimates',
    icon: <EstimateIcon />,
    children: [
      { label: 'Estimate List', path: '/estimates' },
      { label: 'Create Estimate', path: '/estimates/create' },
    ],
  },
  {
    label: 'Tenders',
    icon: <TenderIcon />,
    children: [
      { label: 'Tender List', path: '/tenders' },
      { label: 'Bid Evaluation', path: '/tenders/bid-evaluation' },
    ],
  },
  { label: 'Workflow', icon: <WorkflowIcon />, path: '/workflow' },
  {
    label: 'Billing',
    icon: <BillingIcon />,
    children: [
      { label: 'Measurement Books', path: '/billing/measurement-books' },
      { label: 'RA Bills', path: '/billing/ra-bills' },
    ],
  },
  { label: 'Analytics', icon: <AnalyticsIcon />, path: '/analytics' },
  { label: 'Documents', icon: <DocumentsIcon />, path: '/documents' },
];

const DRAWER_WIDTH = 260;
const COLLAPSED_WIDTH = 72;

const Sidebar: React.FC = () => {
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('md'));
  const location = useLocation();
  const navigate = useNavigate();
  
  const { 
    sidebarOpen, 
    setSidebarOpen, 
    sidebarCollapsed, 
    toggleSidebarCollapsed 
  } = useUIStore();

  const [openGroups, setOpenGroups] = React.useState<Record<string, boolean>>({
    'SSR Center': true,
  });

  const toggleGroup = (label: string) => {
    if (sidebarCollapsed && !isMobile) {
      toggleSidebarCollapsed();
      setOpenGroups((prev) => ({ ...prev, [label]: true }));
    } else {
      setOpenGroups((prev) => ({ ...prev, [label]: !prev[label] }));
    }
  };

  const isActive = (path: string) => location.pathname === path;
  const isGroupActive = (children: { path: string }[]) =>
    children.some((c) => location.pathname.startsWith(c.path));

  const handleNavigate = (path: string) => {
    navigate(path);
    if (isMobile) setSidebarOpen(false);
  };

  const drawerContent = (
    <Box sx={{ height: '100%', display: 'flex', flexDirection: 'column', backgroundColor: '#0f172a', color: 'white' }}>
      <Box
        sx={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: (sidebarCollapsed && !isMobile) ? 'center' : 'space-between',
          px: (sidebarCollapsed && !isMobile) ? 0 : 2,
          py: 2,
          minHeight: 56,
        }}
      >
        {(!sidebarCollapsed || isMobile) && (
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
            <Box
              sx={{
                width: 28,
                height: 28,
                borderRadius: 0.75,
                backgroundColor: 'primary.main',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                boxShadow: '0 0 12px rgba(37, 99, 235, 0.4)',
              }}
            >
              <Typography variant="h6" color="white" sx={{ fontWeight: 900, fontSize: '1rem' }}>
                I
              </Typography>
            </Box>
            <Typography variant="subtitle1" sx={{ fontWeight: 800, color: 'white', letterSpacing: '-0.02em' }}>
              InfraLedger
            </Typography>
          </Box>
        )}
        {!isMobile && (
          <IconButton
            size="small"
            onClick={toggleSidebarCollapsed}
            sx={{ color: 'rgba(255,255,255,0.5)', '&:hover': { color: 'white', backgroundColor: 'rgba(255,255,255,0.05)' } }}
          >
            {sidebarCollapsed ? <ChevronRightIcon /> : <ChevronLeftIcon />}
          </IconButton>
        )}
      </Box>

      <List sx={{ px: 0, pb: 2, flexGrow: 1, overflowY: 'auto', overflowX: 'hidden' }}>
        {NAV_ITEMS.map((item) => {
          const hasChildren = !!item.children;
          const groupActive = hasChildren ? isGroupActive(item.children!) : false;
          const singleActive = item.path ? isActive(item.path) : false;
          const isSelected = hasChildren ? groupActive : singleActive;

          if (hasChildren) {
            return (
              <React.Fragment key={item.label}>
                <ListItem disablePadding sx={{ display: 'block' }}>
                  <Tooltip title={(sidebarCollapsed && !isMobile) ? item.label : ""} placement="right">
                    <ListItemButton
                      onClick={() => toggleGroup(item.label)}
                      selected={isSelected}
                      sx={{
                        minHeight: 40,
                        justifyContent: (sidebarCollapsed && !isMobile) ? 'center' : 'initial',
                        px: 2,
                        mx: 1,
                        borderRadius: 1.5,
                        mb: 0.5,
                        backgroundColor: isSelected ? alpha(theme.palette.primary.main, 0.15) : 'transparent',
                        '&:hover': { backgroundColor: alpha('#ffffff', 0.05) },
                        '&.Mui-selected': {
                          backgroundColor: alpha(theme.palette.primary.main, 0.2),
                          '&:hover': { backgroundColor: alpha(theme.palette.primary.main, 0.3) },
                        },
                      }}
                    >
                      <ListItemIcon
                        sx={{
                          minWidth: 0,
                          mr: (sidebarCollapsed && !isMobile) ? 0 : 1.5,
                          justifyContent: 'center',
                          color: isSelected ? 'primary.main' : 'rgba(255,255,255,0.5)',
                        }}
                      >
                        {item.icon}
                      </ListItemIcon>
                      {(!sidebarCollapsed || isMobile) && (
                        <>
                          <ListItemText
                            primary={item.label}
                            primaryTypographyProps={{
                              fontSize: '0.8125rem',
                              fontWeight: isSelected ? 700 : 500,
                              color: isSelected ? 'white' : 'rgba(255,255,255,0.7)',
                            }}
                          />
                          {openGroups[item.label] ? (
                            <ExpandLess sx={{ fontSize: 16, color: 'rgba(255,255,255,0.3)' }} />
                          ) : (
                            <ExpandMore sx={{ fontSize: 16, color: 'rgba(255,255,255,0.3)' }} />
                          )}
                        </>
                      )}
                    </ListItemButton>
                  </Tooltip>
                </ListItem>
                {(!sidebarCollapsed || isMobile) && (
                  <Collapse in={openGroups[item.label]} timeout="auto" unmountOnExit>
                    <List disablePadding sx={{ mb: 1 }}>
                      {item.children!.map((child) => {
                        const childActive = isActive(child.path);
                        return (
                          <ListItem key={child.path} disablePadding sx={{ display: 'block' }}>
                            <ListItemButton
                              onClick={() => handleNavigate(child.path)}
                              selected={childActive}
                              sx={{
                                minHeight: 32,
                                pl: 5.5,
                                pr: 2,
                                mx: 1,
                                borderRadius: 1.25,
                                mb: 0.25,
                                '&:hover': { backgroundColor: alpha('#ffffff', 0.03) },
                                backgroundColor: childActive ? alpha(theme.palette.primary.main, 0.1) : 'transparent',
                                '&.Mui-selected': {
                                  backgroundColor: alpha(theme.palette.primary.main, 0.1),
                                  '&:hover': { backgroundColor: alpha(theme.palette.primary.main, 0.15) },
                                },
                              }}
                            >
                              <ListItemText
                                primary={child.label}
                                primaryTypographyProps={{
                                  fontSize: '0.75rem',
                                  fontWeight: childActive ? 700 : 500,
                                  color: childActive ? 'white' : 'rgba(255,255,255,0.5)',
                                }}
                              />
                            </ListItemButton>
                          </ListItem>
                        );
                      })}
                    </List>
                  </Collapse>
                )}
              </React.Fragment>
            );
          }

          return (
            <ListItem key={item.label} disablePadding sx={{ display: 'block' }}>
              <Tooltip title={(sidebarCollapsed && !isMobile) ? item.label : ""} placement="right">
                <ListItemButton
                  onClick={() => item.path && handleNavigate(item.path)}
                  selected={isSelected}
                  sx={{
                    minHeight: 40,
                    justifyContent: (sidebarCollapsed && !isMobile) ? 'center' : 'initial',
                    px: 2,
                    mx: 1,
                    borderRadius: 1.5,
                    mb: 0.5,
                    '&:hover': { backgroundColor: alpha('#ffffff', 0.05) },
                    backgroundColor: isSelected ? theme.palette.primary.main : 'transparent',
                    '&.Mui-selected': {
                      backgroundColor: theme.palette.primary.main,
                      boxShadow: `0 4px 12px ${alpha(theme.palette.primary.main, 0.3)}`,
                      '&:hover': { backgroundColor: theme.palette.primary.dark },
                    },
                  }}
                >
                  <ListItemIcon
                    sx={{
                      minWidth: 0,
                      mr: (sidebarCollapsed && !isMobile) ? 0 : 1.5,
                      justifyContent: 'center',
                      color: isSelected ? 'white' : 'rgba(255,255,255,0.5)',
                    }}
                  >
                    {item.icon}
                  </ListItemIcon>
                  {(!sidebarCollapsed || isMobile) && (
                    <ListItemText
                      primary={item.label}
                      primaryTypographyProps={{
                        fontSize: '0.8125rem',
                        fontWeight: isSelected ? 700 : 500,
                        color: isSelected ? 'white' : 'rgba(255,255,255,0.7)',
                      }}
                    />
                  )}
                </ListItemButton>
              </Tooltip>
            </ListItem>
          );
        })}
      </List>

      <Box sx={{ p: 1.5, mt: 'auto', borderTop: '1px solid rgba(255,255,255,0.05)' }}>
        <ListItemButton
          onClick={() => handleNavigate('/copilot')}
          sx={{
            minHeight: 40,
            borderRadius: 1.5,
            backgroundColor: alpha(theme.palette.primary.main, 0.1),
            '&:hover': { backgroundColor: alpha(theme.palette.primary.main, 0.2) },
          }}
        >
          <ListItemIcon sx={{ minWidth: 0, mr: (sidebarCollapsed && !isMobile) ? 0 : 1.5, color: 'primary.main' }}>
            <AIIcon fontSize="small" />
          </ListItemIcon>
          {(!sidebarCollapsed || isMobile) && (
            <ListItemText
              primary="AI CoPilot"
              primaryTypographyProps={{ fontSize: '0.8125rem', fontWeight: 700, color: 'white' }}
            />
          )}
        </ListItemButton>
      </Box>
    </Box>
  );

  return (
    <Box
      component="nav"
      sx={{ 
        width: { md: sidebarCollapsed ? COLLAPSED_WIDTH : DRAWER_WIDTH }, 
        flexShrink: { md: 0 },
        position: 'fixed',
        left: 0,
        top: 0,
        height: '100vh',
        zIndex: (theme) => theme.zIndex.drawer,
        transition: theme.transitions.create('width', {
          easing: theme.transitions.easing.sharp,
          duration: theme.transitions.duration.shorter,
        }),
      }}
    >
      <Drawer
        variant={isMobile ? 'temporary' : 'permanent'}
        open={isMobile ? sidebarOpen : true}
        onClose={() => setSidebarOpen(false)}
        ModalProps={{ keepMounted: true }}
        sx={{
          '& .MuiDrawer-paper': {
            width: isMobile ? DRAWER_WIDTH : (sidebarCollapsed ? COLLAPSED_WIDTH : DRAWER_WIDTH),
            backgroundColor: '#0f172a',
            borderRight: 'none',
            overflowX: 'hidden',
            transition: theme.transitions.create('width', {
              easing: theme.transitions.easing.sharp,
              duration: theme.transitions.duration.shorter,
            }),
          },
        }}
      >
        {drawerContent}
      </Drawer>
    </Box>
  );
};

export default Sidebar;

```

### File: `frontend/src/components/layout/Topbar.tsx`

```tsx
import React from 'react';
import {
  AppBar,
  Toolbar,
  Typography,
  IconButton,
  Badge,
  Box,
  Menu,
  MenuItem,
  Avatar,
  Divider,
  ListItemIcon,
  ListItemText,
  Tooltip,
  alpha,
  useTheme,
  useMediaQuery,
  Breadcrumbs,
  Link,
} from '@mui/material';
import {
  NotificationsOutlined as NotificationsIcon,
  AutoAwesomeOutlined as CoPilotIcon,
  LogoutOutlined as LogoutIcon,
  PersonOutline as PersonIcon,
  SettingsOutlined as SettingsIcon,
  BusinessOutlined as BusinessIcon,
  Menu as MenuIcon,
  Search as SearchIcon,
  NavigateNext as NavigateNextIcon,
} from '@mui/icons-material';
import { useNavigate, useLocation } from 'react-router-dom';
import { useAuthStore } from '../../stores/authStore';
import { useUIStore } from '../../stores/uiStore';
import { ROLE_LABELS } from '../../types/auth';

const Topbar: React.FC = () => {
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('md'));
  const navigate = useNavigate();
  const location = useLocation();
  const { user, logout } = useAuthStore();
  const { setCopilotOpen, toggleSidebar, sidebarCollapsed } = useUIStore();

  const [anchorEl, setAnchorEl] = React.useState<null | HTMLElement>(null);

  const pathnames = location.pathname.split('/').filter((x) => x);
  const DRAWER_WIDTH = 260;
  const COLLAPSED_WIDTH = 72;
  const TOPBAR_HEIGHT = 56;

  const currentSidebarWidth = isMobile ? 0 : (sidebarCollapsed ? COLLAPSED_WIDTH : DRAWER_WIDTH);

  return (
    <AppBar
      position="fixed"
      elevation={0}
      sx={{
        width: `calc(100% - ${currentSidebarWidth}px)`,
        ml: `${currentSidebarWidth}px`,
        zIndex: (theme) => theme.zIndex.drawer + 1,
        backgroundColor: 'rgba(255, 255, 255, 0.8)',
        backdropFilter: 'blur(12px)',
        color: 'text.primary',
        borderBottom: '1px solid #e2e8f0',
        transition: theme.transitions.create(['width', 'margin-left'], {
          easing: theme.transitions.easing.sharp,
          duration: theme.transitions.duration.shorter,
        }),
      }}
    >
      <Toolbar sx={{ minHeight: `${TOPBAR_HEIGHT}px !important`, px: { xs: 1.5, md: 3 } }}>
        <IconButton
          color="inherit"
          aria-label="open drawer"
          edge="start"
          onClick={toggleSidebar}
          sx={{ mr: 1, display: { md: 'none' } }}
        >
          <MenuIcon fontSize="small" />
        </IconButton>

        <Box sx={{ display: 'flex', flexDirection: 'column', overflow: 'hidden' }}>
          <Breadcrumbs 
            separator={<NavigateNextIcon sx={{ fontSize: 14 }} />} 
            aria-label="breadcrumb"
            sx={{ 
              '& .MuiBreadcrumbs-li': { fontSize: '0.7rem', color: 'text.secondary', fontWeight: 500 },
              mb: -0.2
            }}
          >
            <Link underline="hover" color="inherit" href="/dashboard" sx={{ display: 'flex', alignItems: 'center' }}>
              InfraLedger
            </Link>
            {pathnames.map((value, index) => {
              const last = index === pathnames.length - 1;
              const to = `/${pathnames.slice(0, index + 1).join('/')}`;
              return last ? (
                <Typography key={to} color="text.primary" sx={{ fontSize: '0.7rem', fontWeight: 600, textTransform: 'capitalize' }}>
                  {value.replace(/-/g, ' ')}
                </Typography>
              ) : (
                <Link key={to} underline="hover" color="inherit" href={to} sx={{ textTransform: 'capitalize' }}>
                  {value.replace(/-/g, ' ')}
                </Link>
              );
            })}
          </Breadcrumbs>
          <Typography variant="subtitle2" sx={{ fontWeight: 800, color: 'text.primary', lineHeight: 1.2, whiteSpace: 'nowrap' }}>
            {pathnames[pathnames.length - 1]?.replace(/-/g, ' ').toUpperCase() || 'DASHBOARD'}
          </Typography>
        </Box>

        <Box sx={{ flexGrow: 1 }} />

        <Box sx={{ display: 'flex', alignItems: 'center', gap: { xs: 0.5, md: 1 } }}>
          <Tooltip title="Global Search">
            <IconButton size="small" sx={{ color: 'text.secondary' }}>
              <SearchIcon fontSize="small" />
            </IconButton>
          </Tooltip>

          <Tooltip title="AI CoPilot">
            <IconButton
              size="small"
              onClick={() => setCopilotOpen(true)}
              sx={{
                color: 'primary.main',
                backgroundColor: alpha(theme.palette.primary.main, 0.05),
                '&:hover': { backgroundColor: alpha(theme.palette.primary.main, 0.1) },
              }}
            >
              <CoPilotIcon fontSize="small" />
            </IconButton>
          </Tooltip>

          <Tooltip title="Notifications">
            <IconButton size="small" sx={{ color: 'text.secondary' }}>
              <Badge badgeContent={0} color="error" variant="dot">
                <NotificationsIcon fontSize="small" />
              </Badge>
            </IconButton>
          </Tooltip>

          <Divider orientation="vertical" flexItem sx={{ mx: 1, height: 20, my: 'auto' }} />

          <Box
            sx={{
              display: 'flex',
              alignItems: 'center',
              cursor: 'pointer',
              padding: '2px 4px',
              borderRadius: 1.5,
              transition: 'all 0.2s',
              '&:hover': { backgroundColor: '#f1f5f9' }
            }}
            onClick={(e) => setAnchorEl(e.currentTarget)}
          >
            <Avatar
              sx={{
                width: 28,
                height: 28,
                fontSize: '0.75rem',
                bgcolor: 'primary.main',
                fontWeight: 700
              }}
            >
              {user?.username?.charAt(0).toUpperCase() || 'U'}
            </Avatar>
            {!isMobile && (
              <Box sx={{ ml: 1, display: { xs: 'none', sm: 'block' } }}>
                <Typography variant="caption" sx={{ fontWeight: 800, color: 'text.primary', display: 'block', lineHeight: 1 }}>
                  {user?.username}
                </Typography>
                <Typography variant="caption" sx={{ color: 'text.secondary', fontSize: '10px' }}>
                  {user?.role ? ROLE_LABELS[user.role] : 'Admin'}
                </Typography>
              </Box>
            )}
          </Box>
        </Box>

        <Menu
          anchorEl={anchorEl}
          open={Boolean(anchorEl)}
          onClose={() => setAnchorEl(null)}
          transformOrigin={{ horizontal: 'right', vertical: 'top' }}
          anchorOrigin={{ horizontal: 'right', vertical: 'bottom' }}
          PaperProps={{
            elevation: 4,
            sx: {
              mt: 1,
              minWidth: 180,
              borderRadius: 2,
              border: '1px solid #e2e8f0',
              '& .MuiMenuItem-root': {
                px: 1.5,
                py: 0.75,
                borderRadius: 1,
                mx: 0.75,
                my: 0.25,
                fontSize: '0.8125rem'
              }
            }
          }}
        >
          <MenuItem onClick={() => setAnchorEl(null)}>
            <ListItemIcon><PersonIcon fontSize="small" /></ListItemIcon>
            <ListItemText primary="My Profile" />
          </MenuItem>
          <MenuItem onClick={() => setAnchorEl(null)}>
            <ListItemIcon><SettingsIcon fontSize="small" /></ListItemIcon>
            <ListItemText primary="Settings" />
          </MenuItem>
          <Divider sx={{ my: 0.5 }} />
          <MenuItem onClick={() => { setAnchorEl(null); logout(); }} sx={{ color: 'error.main' }}>
            <ListItemIcon><LogoutIcon fontSize="small" color="error" /></ListItemIcon>
            <ListItemText primary="Logout" />
          </MenuItem>
        </Menu>
      </Toolbar>
    </AppBar>
  );
};

export default Topbar;

```

### File: `frontend/src/components/layout/WorkspaceShell.tsx`

```tsx
import React from 'react';
import { Box, Typography, Stack, Divider, Paper, alpha, useTheme } from '@mui/material';

interface WorkspaceShellProps {
  title?: string;
  subtitle?: string;
  actions?: React.ReactNode;
  toolbar?: React.ReactNode;
  children: React.ReactNode;
  fullWidth?: boolean;
  padding?: number | string | object;
  loading?: boolean;
}

const WorkspaceShell: React.FC<WorkspaceShellProps> = ({
  title,
  subtitle,
  actions,
  toolbar,
  children,
  fullWidth = true,
  padding = { xs: 1.5, md: 3 },
  loading = false,
}) => {
  const theme = useTheme();

  return (
    <Box 
      sx={{ 
        display: 'flex', 
        flexDirection: 'column', 
        height: '100%', 
        width: '100%',
        backgroundColor: 'background.default',
        position: 'relative'
      }}
    >
      {/* Header Area */}
      {(title || subtitle || actions) && (
        <Box 
          sx={{ 
            px: padding, 
            py: 2, 
            backgroundColor: 'background.paper', 
            borderBottom: '1px solid',
            borderColor: 'divider',
          }}
        >
          <Stack direction="row" justifyContent="space-between" alignItems="center">
            <Box>
              {title && (
                <Typography variant="h5" sx={{ fontWeight: 800, color: 'text.primary', letterSpacing: '-0.02em' }}>
                  {title}
                </Typography>
              )}
              {subtitle && (
                <Typography variant="body2" color="text.secondary" sx={{ mt: 0.5 }}>
                  {subtitle}
                </Typography>
              )}
            </Box>
            {actions && <Stack direction="row" spacing={1.5}>{actions}</Stack>}
          </Stack>
        </Box>
      )}

      {/* Toolbar Area */}
      {toolbar && (
        <Paper 
          elevation={0}
          sx={{ 
            px: padding, 
            py: 1.5, 
            backgroundColor: alpha(theme.palette.background.paper, 0.7),
            backdropFilter: 'blur(8px)',
            borderBottom: '1px solid',
            borderColor: 'divider',
            zIndex: 10,
            borderRadius: 0
          }}
        >
          {toolbar}
        </Paper>
      )}

      {/* Content Area */}
      <Box 
        sx={{ 
          flexGrow: 1, 
          overflow: 'auto',
          width: '100%',
          display: 'flex',
          flexDirection: 'column',
          p: fullWidth ? 0 : padding,
        }}
      >
        <Box sx={{ 
          maxWidth: fullWidth ? '100%' : '1600px', 
          mx: fullWidth ? 0 : 'auto',
          width: '100%',
          flexGrow: 1,
          display: 'flex',
          flexDirection: 'column'
        }}>
          {children}
        </Box>
      </Box>
    </Box>
  );
};

export default WorkspaceShell;

```

### File: `frontend/src/components/ssr/ExcelWorkspace.tsx`

```tsx
import React, { useMemo, useRef } from 'react';
import { 
  Box, 
  Table, 
  TableBody, 
  TableCell, 
  TableContainer, 
  TableHead, 
  TableRow, 
  Paper, 
  Tabs, 
  Tab, 
  Typography,
  Stack,
  alpha,
  useTheme
} from '@mui/material';
import { 
  useReactTable, 
  getCoreRowModel, 
  flexRender,
  createColumnHelper
} from '@tanstack/react-table';
import { useVirtualizer } from '@tanstack/react-virtual';
import { SSRSheet, ExplorerRowData } from '../../types/ssr';

interface ExcelWorkspaceProps {
  sheets: SSRSheet[];
  selectedSheetIndex: number;
  onSheetChange: (index: number) => void;
  rows: ExplorerRowData[];
  density: 'compact' | 'standard';
  loading?: boolean;
}

const ROW_TYPE_STYLES: Record<string, { bg: string; fontWeight: number; color: string }> = {
  title: { bg: '#eff6ff', fontWeight: 800, color: '#1e40af' },
  header: { bg: '#f8fafc', fontWeight: 700, color: '#475569' },
  subheader: { bg: '#f1f5f9', fontWeight: 600, color: '#475569' },
  data: { bg: '#ffffff', fontWeight: 400, color: '#1e293b' },
  footer: { bg: '#f8fafc', fontWeight: 700, color: '#1e293b' },
  empty: { bg: '#ffffff', fontWeight: 400, color: '#94a3b8' },
  other: { bg: '#ffffff', fontWeight: 400, color: '#1e293b' },
};

const ExcelWorkspace: React.FC<ExcelWorkspaceProps> = ({
  sheets,
  selectedSheetIndex,
  onSheetChange,
  rows,
  density,
  loading = false,
}) => {
  const theme = useTheme();
  const parentRef = useRef<HTMLDivElement>(null);

  const selectedSheet = sheets[selectedSheetIndex];
  
  // Find max columns to define table structure
  const maxCols = useMemo(() => {
    let max = 0;
    rows.forEach(row => {
      row.cells.forEach(cell => {
        if (cell.col > max) max = cell.col;
      });
    });
    return max + 1;
  }, [rows]);

  const columns = useMemo(() => {
    const cols = [];
    // Row Index column (Sticky)
    cols.push({
      id: 'row_index',
      header: '#',
      accessorKey: 'row_index',
      size: 50,
    });

    for (let i = 0; i < maxCols; i++) {
      cols.push({
        id: `col_${i}`,
        header: String.fromCharCode(65 + (i % 26)) + (i >= 26 ? Math.floor(i / 26) : ''),
        accessorFn: (row: ExplorerRowData) => {
          const cell = row.cells.find(c => c.col === i);
          return cell ? cell.value : '';
        },
        size: 150,
      });
    }
    return cols;
  }, [maxCols]);

  const table = useReactTable({
    data: rows,
    columns,
    getCoreRowModel: getCoreRowModel(),
  });

  const { rows: tableRows } = table.getRowModel();

  const rowVirtualizer = useVirtualizer({
    count: tableRows.length,
    getScrollElement: () => parentRef.current,
    estimateSize: () => (density === 'compact' ? 32 : 44),
    overscan: 10,
  });

  return (
    <Box sx={{ display: 'flex', flexDirection: 'column', height: '100%', overflow: 'hidden' }}>
      {/* Sheet Tabs */}
      <Box sx={{ borderBottom: 1, borderColor: 'divider', backgroundColor: 'background.paper' }}>
        <Tabs
          value={selectedSheetIndex}
          onChange={(_, val) => onSheetChange(val)}
          variant="scrollable"
          scrollButtons="auto"
          sx={{ minHeight: 40 }}
        >
          {sheets.map((sheet, idx) => (
            <Tab 
              key={sheet.id} 
              label={
                <Stack direction="row" spacing={1} alignItems="center">
                  <Typography variant="caption" sx={{ fontWeight: 700 }}>{sheet.sheet_name}</Typography>
                  {sheet.data_rows && (
                    <Typography variant="caption" color="text.secondary" sx={{ fontSize: '10px' }}>
                      [{sheet.data_rows.length} rows]
                    </Typography>
                  )}
                </Stack>
              }
              sx={{ py: 1, minHeight: 40 }}
            />
          ))}
        </Tabs>
      </Box>

      {/* Virtualized Table Container */}
      <Box 
        ref={parentRef}
        sx={{ 
          flexGrow: 1, 
          overflow: 'auto', 
          backgroundColor: '#f1f5f9',
          position: 'relative'
        }}
      >
        <Table 
          stickyHeader 
          sx={{ 
            borderCollapse: 'separate', 
            borderSpacing: 0,
            tableLayout: 'fixed',
            width: 'fit-content',
            minWidth: '100%'
          }}
        >
          <TableHead>
            {table.getHeaderGroups().map(headerGroup => (
              <TableRow key={headerGroup.id}>
                {headerGroup.headers.map((header, idx) => (
                  <TableCell
                    key={header.id}
                    sx={{
                      width: header.column.getSize(),
                      backgroundColor: '#f8fafc',
                      color: '#64748b',
                      fontSize: '11px',
                      fontWeight: 800,
                      borderRight: '1px solid #e2e8f0',
                      borderBottom: '2px solid #cbd5e1',
                      textAlign: 'center',
                      position: idx === 0 ? 'sticky' : 'relative',
                      left: idx === 0 ? 0 : 'auto',
                      zIndex: idx === 0 ? 11 : 1,
                      p: 0.5
                    }}
                  >
                    {flexRender(header.column.columnDef.header, header.getContext())}
                  </TableCell>
                ))}
              </TableRow>
            ))}
          </TableHead>
          <TableBody sx={{ position: 'relative', height: `${rowVirtualizer.getTotalSize()}px` }}>
            {rowVirtualizer.getVirtualItems().map(virtualRow => {
              const row = tableRows[virtualRow.index];
              const rowData = row.original as ExplorerRowData;
              const style = ROW_TYPE_STYLES[rowData.row_type] || ROW_TYPE_STYLES.data;

              return (
                <TableRow
                  key={virtualRow.key}
                  data-index={virtualRow.index}
                  ref={rowVirtualizer.measureElement}
                  sx={{
                    position: 'absolute',
                    top: 0,
                    transform: `translateY(${virtualRow.start}px)`,
                    width: '100%',
                    display: 'flex',
                    backgroundColor: style.bg,
                    '&:hover': { backgroundColor: alpha(theme.palette.primary.main, 0.05) }
                  }}
                >
                  {row.getVisibleCells().map((cell, idx) => (
                    <TableCell
                      key={cell.id}
                      sx={{
                        width: cell.column.getSize(),
                        fontSize: density === 'compact' ? '0.75rem' : '0.8125rem',
                        fontWeight: style.fontWeight,
                        color: style.color,
                        borderRight: '1px solid #e2e8f0',
                        borderBottom: '1px solid #e2e8f0',
                        whiteSpace: 'nowrap',
                        overflow: 'hidden',
                        textOverflow: 'ellipsis',
                        py: density === 'compact' ? 0.5 : 1,
                        px: 1.5,
                        position: idx === 0 ? 'sticky' : 'relative',
                        left: idx === 0 ? 0 : 'auto',
                        zIndex: idx === 0 ? 10 : 1,
                        backgroundColor: 'inherit'
                      }}
                    >
                      {flexRender(cell.column.columnDef.cell, cell.getContext())}
                    </TableCell>
                  ))}
                </TableRow>
              );
            })}
          </TableBody>
        </Table>

        {loading && rows.length === 0 && (
           <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100%', width: '100%' }}>
             <Typography color="text.secondary">Loading sheet data...</Typography>
           </Box>
        )}

        {!loading && rows.length === 0 && (
          <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100%', width: '100%' }}>
            <Typography color="text.secondary">No data available in this sheet.</Typography>
          </Box>
        )}
      </Box>
    </Box>
  );
};

export default ExcelWorkspace;

```

### File: `frontend/src/components/ssr/IngestionMonitor.tsx`

```tsx
import React, { useEffect, useRef } from 'react';
import {
  Box,
  Typography,
  IconButton,
  Tooltip,
  Paper,
} from '@mui/material';
import {
  ContentCopy as CopyIcon,
  Terminal as TerminalIcon,
  FiberManualRecord as DotIcon,
} from '@mui/icons-material';
import type { LogEntry } from '../../types/ssr';

interface IngestionMonitorProps {
  logs: LogEntry[];
  status: string;
}

const IngestionMonitor: React.FC<IngestionMonitorProps> = ({ logs, status }) => {
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [logs]);

  const copyToClipboard = () => {
    const text = logs
      .map((l) => `[${l.timestamp}] ${l.level}: ${l.message}`)
      .join('\n');
    navigator.clipboard.writeText(text);
  };

  const getLevelColor = (level: string) => {
    switch (level) {
      case 'ERROR':
        return '#ff4444';
      case 'WARNING':
        return '#ffbb33';
      case 'SUCCESS':
        return '#00c851';
      default:
        return '#33b5e5';
    }
  };

  return (
    <Paper
      elevation={0}
      sx={{
        bgcolor: '#1e1e1e',
        color: '#d4d4d4',
        fontFamily: 'Consolas, Monaco, "Andale Mono", "Ubuntu Mono", monospace',
        fontSize: '0.85rem',
        borderRadius: 1,
        overflow: 'hidden',
        border: '1px solid #333',
        display: 'flex',
        flexDirection: 'column',
        height: 300,
      }}
    >
      <Box
        sx={{
          bgcolor: '#333',
          px: 1.5,
          py: 0.75,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
        }}
      >
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
          <TerminalIcon sx={{ fontSize: 16, color: '#999' }} />
          <Typography variant="caption" sx={{ color: '#999', fontWeight: 'bold', letterSpacing: 0.5 }}>
            SSR INGESTION MONITOR v1.0
          </Typography>
          {status === 'processing' && (
            <DotIcon
              sx={{
                fontSize: 12,
                color: '#00c851',
                animation: 'pulse 1.5s infinite',
                '@keyframes pulse': {
                  '0%': { opacity: 1 },
                  '50%': { opacity: 0.3 },
                  '100%': { opacity: 1 },
                },
              }}
            />
          )}
        </Box>
        <Tooltip title="Copy Logs">
          <IconButton size="small" onClick={copyToClipboard} sx={{ color: '#999' }}>
            <CopyIcon sx={{ fontSize: 16 }} />
          </IconButton>
        </Tooltip>
      </Box>

      <Box
        ref={scrollRef}
        sx={{
          flex: 1,
          overflowY: 'auto',
          p: 1.5,
          '&::-webkit-scrollbar': { width: 6 },
          '&::-webkit-scrollbar-thumb': { bgcolor: '#444', borderRadius: 3 },
        }}
      >
        {logs.length === 0 && (
          <Typography variant="caption" sx={{ color: '#666', fontStyle: 'italic' }}>
            Waiting for process initialization...
          </Typography>
        )}
        {logs.map((log, i) => (
          <Box key={i} sx={{ mb: 0.5, display: 'flex', gap: 1.5 }}>
            <Typography
              component="span"
              sx={{ color: '#569cd6', minWidth: 85, flexShrink: 0, fontSize: 'inherit' }}
            >
              [{log.timestamp}]
            </Typography>
            <Typography
              component="span"
              sx={{
                color: getLevelColor(log.level),
                fontWeight: 'bold',
                minWidth: 65,
                flexShrink: 0,
                fontSize: 'inherit',
              }}
            >
              {log.level}
            </Typography>
            <Typography component="span" sx={{ color: '#d4d4d4', fontSize: 'inherit' }}>
              {log.message}
            </Typography>
          </Box>
        ))}
        {status === 'processing' && (
          <Box sx={{ display: 'flex', gap: 1.5 }}>
            <Typography component="span" sx={{ color: '#666', fontSize: 'inherit' }}>
              _
            </Typography>
          </Box>
        )}
      </Box>
    </Paper>
  );
};

export default IngestionMonitor;

```

### File: `frontend/src/components/ssr/PDFOriginalPanel.tsx`

```tsx
import React from 'react';
import { Box, Typography, alpha } from '@mui/material';
import { SSRMarkdownPage } from '../../types/ssr';

interface PDFOriginalPanelProps {
  page: SSRMarkdownPage | null;
  loading?: boolean;
}

const PDFOriginalPanel: React.FC<PDFOriginalPanelProps> = ({ page, loading = false }) => {
  if (loading) {
    return (
      <Box sx={{ p: 4, textAlign: 'center' }}>
        <Typography color="text.secondary">Loading original preview...</Typography>
      </Box>
    );
  }

  if (!page) {
    return (
      <Box sx={{ height: '100%', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <Typography color="text.secondary">Select a page to view original</Typography>
      </Box>
    );
  }

  return (
    <Box 
      sx={{ 
        height: '100%', 
        backgroundColor: '#525659', // Standard PDF viewer background
        display: 'flex', 
        flexDirection: 'column',
        overflow: 'auto',
        p: 2
      }}
    >
      <Box 
        sx={{ 
          maxWidth: '100%', 
          width: 'fit-content', 
          mx: 'auto', 
          backgroundColor: 'white',
          boxShadow: '0 4px 12px rgba(0,0,0,0.3)',
          minHeight: '800px',
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          justifyContent: 'center',
          p: 1
        }}
      >
        {page.page_image ? (
          <img 
            src={page.page_image} 
            alt={`Page ${page.page_number} original`}
            style={{ maxWidth: '100%', height: 'auto', display: 'block' }}
          />
        ) : (
          <Box sx={{ p: 4, textAlign: 'center' }}>
            <Typography variant="h6" color="text.secondary" gutterBottom>
              Page {page.page_number} Original
            </Typography>
            <Typography variant="body2" color="text.disabled">
              Original page preview not available for this document.
            </Typography>
            <Box 
              sx={{ 
                mt: 4, 
                width: 200, 
                height: 300, 
                border: '2px dashed', 
                borderColor: 'divider', 
                mx: 'auto',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center'
              }}
            >
              <Typography variant="caption" color="text.disabled">PDF SNAPSHOT</Typography>
            </Box>
          </Box>
        )}
      </Box>
    </Box>
  );
};

export default PDFOriginalPanel;

```

### File: `frontend/src/layouts/MainLayout.tsx`

```tsx
import React, { Suspense } from 'react';
import { Box, useTheme, useMediaQuery } from '@mui/material';
import { Outlet } from 'react-router-dom';
import Sidebar from '../components/layout/Sidebar';
import Topbar from '../components/layout/Topbar';
import CoPilotWidget from '../components/copilot/CoPilotWidget';
import LoadingState from '../components/common/LoadingState';
import { useUIStore } from '../stores/uiStore';

const MainLayout: React.FC = () => {
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('md'));
  const { sidebarCollapsed } = useUIStore();

  const DRAWER_WIDTH = 260;
  const COLLAPSED_WIDTH = 72;
  const TOPBAR_HEIGHT = 56;

  // Actual sidebar width based on state and viewport
  const currentSidebarWidth = isMobile ? 0 : (sidebarCollapsed ? COLLAPSED_WIDTH : DRAWER_WIDTH);

  return (
    <Box sx={{ display: 'flex', height: '100vh', width: '100vw', overflow: 'hidden', backgroundColor: 'background.default' }}>
      <Topbar />
      <Sidebar />
      <Box
        component="main"
        sx={{
          flexGrow: 1,
          display: 'flex',
          flexDirection: 'column',
          height: '100vh',
          width: `calc(100vw - ${currentSidebarWidth}px)`,
          ml: `${currentSidebarWidth}px`,
          mt: `${TOPBAR_HEIGHT}px`,
          transition: theme.transitions.create(['margin-left', 'width'], {
            easing: theme.transitions.easing.sharp,
            duration: theme.transitions.duration.shorter,
          }),
          overflow: 'hidden', // Page content should scroll internally
        }}
      >
        <Box sx={{ flexGrow: 1, overflow: 'auto', position: 'relative' }}>
          <Suspense fallback={<LoadingState />}>
            <Outlet />
          </Suspense>
        </Box>
      </Box>
      <CoPilotWidget />
    </Box>
  );
};

export default MainLayout;

```

### File: `frontend/src/legacy/CoPilot/CoPilotWidget.tsx`

```tsx
import React, { useState, useEffect, useRef } from 'react';
import {
  Box, Paper, Typography, TextField, Button, IconButton, Avatar, Chip,
  Divider, CircularProgress, Dialog, DialogTitle, DialogContent, MenuItem,
  FormControl, InputLabel, Select
} from '@mui/material';
import {
  Send as SendIcon, Close as CloseIcon, SmartToy as BotIcon,
  Person as UserIcon
} from '@mui/icons-material';
import { aiApi } from '../../services/aiApi';

const CoPilotWidget: React.FC = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [conversations, setConversations] = useState<any[]>([]);
  const [currentConversation, setCurrentConversation] = useState<number | null>(null);
  const [messages, setMessages] = useState<any[]>([]);
  const [inputMessage, setInputMessage] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [type, setType] = useState('general');
  const endRef = useRef<HTMLDivElement>(null);

  useEffect(() => { if (isOpen) loadConversations(); }, [isOpen]);
  useEffect(() => { endRef.current?.scrollIntoView({ behavior: 'smooth' }); }, [messages]);

  const loadConversations = async () => {
    try {
      const res = await aiApi.getConversations();
      setConversations(res.data.results || res.data);
    } catch (e) { console.error(e); }
  };

  const startNew = async () => {
    try {
      const res = await aiApi.createConversation({ type, title: `Chat ${new Date().toLocaleTimeString()}` });
      setCurrentConversation(res.data.data.id);
      setMessages([]);
    } catch (e) { console.error(e); }
  };

  const loadConversation = async (id: number) => {
    try {
      const res = await aiApi.getMessages(id);
      setCurrentConversation(id);
      setMessages(res.data.results || res.data);
    } catch (e) { console.error(e); }
  };

  const send = async () => {
    if (!inputMessage.trim() || !currentConversation) return;
    const msg = inputMessage;
    setInputMessage('');
    setMessages(prev => [...prev, { message_type: 'user', content: msg }]);
    setIsLoading(true);
    try {
      const res = await aiApi.sendMessage(currentConversation, msg);
      setMessages(prev => [...prev, res.data.data]);
    } catch (e) { console.error(e); } finally { setIsLoading(false); }
  };

  return (
    <>
      <IconButton onClick={() => setIsOpen(true)} sx={{ position: 'fixed', bottom: 20, right: 20, bgcolor: 'primary.main', color: 'white', '&:hover': { bgcolor: 'primary.dark' } }}>
        <BotIcon />
      </IconButton>
      <Dialog open={isOpen} onClose={() => setIsOpen(false)} fullWidth maxWidth="sm">
        <DialogTitle sx={{ display: 'flex', justifyContent: 'space-between' }}>
          AI CoPilot
          <IconButton onClick={() => setIsOpen(false)}><CloseIcon /></IconButton>
        </DialogTitle>
        <DialogContent sx={{ height: '500px', display: 'flex', flexDirection: 'column' }}>
          {!currentConversation ? (
            <Box sx={{ p: 2, textAlign: 'center' }}>
              <Typography gutterBottom>Start a conversation to get AI assistance</Typography>
              <FormControl fullWidth sx={{ mb: 2 }}>
                <InputLabel>Type</InputLabel>
                <Select value={type} onChange={e => setType(e.target.value)} label="Type">
                  <MenuItem value="general">General</MenuItem>
                  <MenuItem value="ssr_query">SSR Query</MenuItem>
                  <MenuItem value="estimation">Estimation</MenuItem>
                </Select>
              </FormControl>
              <Button variant="contained" onClick={startNew}>Start Chat</Button>
              <Divider sx={{ my: 2 }} />
              {conversations.map(c => (
                <Paper key={c.id} sx={{ p: 1, mb: 1, cursor: 'pointer' }} onClick={() => loadConversation(c.id)}>
                  <Typography variant="body2">{c.title}</Typography>
                </Paper>
              ))}
            </Box>
          ) : (
            <>
              <Box sx={{ flex: 1, overflowY: 'auto', p: 1 }}>
                {messages.map((m, i) => (
                  <Box key={i} sx={{ display: 'flex', mb: 1, justifyContent: m.message_type === 'user' ? 'flex-end' : 'flex-start' }}>
                    <Paper sx={{ p: 1, bgcolor: m.message_type === 'user' ? 'primary.light' : 'grey.200' }}>
                      <Typography variant="body2">{m.content}</Typography>
                    </Paper>
                  </Box>
                ))}
                {isLoading && <CircularProgress size={20} />}
                <div ref={endRef} />
              </Box>
              <Box sx={{ display: 'flex', mt: 1 }}>
                <TextField fullWidth size="small" value={inputMessage} onChange={e => setInputMessage(e.target.value)} onKeyPress={e => e.key === 'Enter' && send()} />
                <IconButton onClick={send} color="primary"><SendIcon /></IconButton>
              </Box>
            </>
          )}
        </DialogContent>
      </Dialog>
    </>
  );
};

export default CoPilotWidget;

```

### File: `frontend/src/legacy/SSRExplorer/ExcelSheetView.tsx`

```tsx
import React, { useState, useEffect } from 'react';
import {
  Box,
  Paper,
  Typography,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  TablePagination,
  CircularProgress,
  Chip
} from '@mui/material';
import { ssrApi } from '../../services/ssrApi';
import { SSRSheet, SSRSourceFile, SSRRow } from '../../types/ssr';

interface ExcelSheetViewProps {
  sheet: SSRSheet;
  sourceFile: SSRSourceFile;
}

const ExcelSheetView: React.FC<ExcelSheetViewProps> = ({ sheet, sourceFile }) => {
  const [rows, setRows] = useState<SSRRow[]>([]);
  const [loading, setLoading] = useState(false);
  const [page, setPage] = useState(0);
  const [rowsPerPage, setRowsPerPage] = useState(50);

  useEffect(() => {
    const loadSheetData = async () => {
      try {
        setLoading(true);
        const response = await ssrApi.explorer.sheetData(sheet.id);
        setRows(response.rows);
      } catch (error) {
        console.error('Failed to load sheet data:', error);
      } finally {
        setLoading(false);
      }
    };

    loadSheetData();
  }, [sheet.id]);

  const handleChangePage = (event: unknown, newPage: number) => {
    setPage(newPage);
  };

  const handleChangeRowsPerPage = (event: React.ChangeEvent<HTMLInputElement>) => {
    setRowsPerPage(parseInt(event.target.value, 10));
    setPage(0);
  };

  const paginatedRows = rows.slice(page * rowsPerPage, page * rowsPerPage + rowsPerPage);

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight={400}>
        <CircularProgress />
      </Box>
    );
  }

  return (
    <Box>
      <Box sx={{ p: 2, borderBottom: 1, borderColor: 'divider' }}>
        <Typography variant="h6" gutterBottom>
          {sheet.sheet_name}
        </Typography>
        <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap' }}>
          <Chip label={`Rows: ${sheet.max_row}`} size="small" />
          <Chip label={`Columns: ${sheet.max_column}`} size="small" />
          {sheet.has_merged_cells && <Chip label="Merged Cells" size="small" />}
        </Box>
      </Box>

      <TableContainer component={Paper} sx={{ maxHeight: 600 }}>
        <Table stickyHeader size="small">
          <TableHead>
            <TableRow>
              <TableCell>#</TableCell>
              {paginatedRows[0]?.cells?.map((cell: any, index: number) => (
                <TableCell key={index} sx={{ fontWeight: 'bold' }}>
                  Col {index + 1}
                </TableCell>
              ))}
            </TableRow>
          </TableHead>
          <TableBody>
            {paginatedRows.map((row) => (
              <TableRow key={row.id}>
                <TableCell sx={{ fontWeight: 'bold', bgcolor: 'grey.100' }}>
                  {row.row_index + 1}
                </TableCell>
                {row.cells?.map((cell: any, cellIndex: number) => (
                  <TableCell
                    key={cellIndex}
                    sx={{
                      bgcolor: cell.is_merged ? 'action.hover' : 'inherit',
                      fontStyle: cell.data_type === 'formula' ? 'italic' : 'normal'
                    }}
                  >
                    {cell.value}
                  </TableCell>
                ))}
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>

      <TablePagination
        rowsPerPageOptions={[10, 25, 50, 100]}
        component="div"
        count={rows.length}
        rowsPerPage={rowsPerPage}
        page={page}
        onPageChange={handleChangePage}
        onRowsPerPageChange={handleChangeRowsPerPage}
      />
    </Box>
  );
};

export default ExcelSheetView;

```

### File: `frontend/src/pages/analytics/AnalyticsPage.tsx`

```tsx
import React from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  LinearProgress,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
} from '@mui/material';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, LineChart, Line } from 'recharts';
import { useQuery } from '@tanstack/react-query';
import { analyticsApi } from '../../services/analyticsApi';
import PageHeader from '../../components/common/PageHeader';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';

const AnalyticsPage: React.FC = () => {
  const [rateCategory, setRateCategory] = React.useState('');

  const { data: stats, isLoading: statsLoading, isError: statsError, refetch } = useQuery({
    queryKey: ['dashboard-stats'],
    queryFn: () => analyticsApi.getDashboardStats(),
  });

  const { data: budgetData, isLoading: budgetLoading } = useQuery({
    queryKey: ['budget-vs-actual'],
    queryFn: () => analyticsApi.getBudgetVsActual(),
  });

  const { data: rateTrends, isLoading: trendsLoading } = useQuery({
    queryKey: ['rate-trends', rateCategory],
    queryFn: () => analyticsApi.getRateTrends(rateCategory || undefined),
  });

  if (statsLoading) return <LoadingState />;
  if (statsError) return <ErrorState onRetry={() => refetch()} />;

  return (
    <Box>
      <PageHeader
        title="Analytics"
        subtitle="Budget analysis, rate trends, and project performance metrics"
      />

      <Grid container spacing={2} sx={{ mb: 3 }}>
        <Grid item xs={12} sm={6} md={3}>
          <Card variant="outlined">
            <CardContent sx={{ py: 2, '&:last-child': { pb: 2 } }}>
              <Typography variant="caption" color="text.secondary">Tenders</Typography>
              <Typography variant="h4" fontWeight={700}>{stats?.tenders ?? 0}</Typography>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card variant="outlined">
            <CardContent sx={{ py: 2, '&:last-child': { pb: 2 } }}>
              <Typography variant="caption" color="text.secondary">Estimates</Typography>
              <Typography variant="h4" fontWeight={700}>{stats?.estimates ?? 0}</Typography>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card variant="outlined">
            <CardContent sx={{ py: 2, '&:last-child': { pb: 2 } }}>
              <Typography variant="caption" color="text.secondary">Active SSR Versions</Typography>
              <Typography variant="h4" fontWeight={700}>{stats?.active_ssr_versions ?? 0}</Typography>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card variant="outlined">
            <CardContent sx={{ py: 2, '&:last-child': { pb: 2 } }}>
              <Typography variant="caption" color="text.secondary">Organizations</Typography>
              <Typography variant="h4" fontWeight={700}>{stats?.tenants ?? 0}</Typography>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      <Grid container spacing={2}>
        <Grid item xs={12} md={6}>
          <Card variant="outlined">
            <CardContent>
              <Typography variant="subtitle2" gutterBottom>Budget vs Actual</Typography>
              {budgetLoading ? (
                <LinearProgress />
              ) : budgetData && budgetData.length > 0 ? (
                <ResponsiveContainer width="100%" height={300}>
                  <BarChart data={budgetData}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="project_name" tick={{ fontSize: 11 }} />
                    <YAxis tick={{ fontSize: 11 }} />
                    <Tooltip />
                    <Legend />
                    <Bar dataKey="budget" fill="#1565c0" name="Budget" />
                    <Bar dataKey="actual" fill="#2e7d32" name="Actual" />
                  </BarChart>
                </ResponsiveContainer>
              ) : (
                <Typography variant="body2" color="text.secondary" sx={{ py: 4, textAlign: 'center' }}>
                  No budget data available
                </Typography>
              )}
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={6}>
          <Card variant="outlined">
            <CardContent>
              <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 2 }}>
                <Typography variant="subtitle2">SSR Rate Trends</Typography>
                <FormControl size="small" sx={{ minWidth: 150 }}>
                  <InputLabel>Category</InputLabel>
                  <Select
                    value={rateCategory}
                    label="Category"
                    onChange={(e) => setRateCategory(e.target.value)}
                  >
                    <MenuItem value="">All</MenuItem>
                    <MenuItem value="Civil">Civil</MenuItem>
                    <MenuItem value="Electrical">Electrical</MenuItem>
                    <MenuItem value="Plumbing">Plumbing</MenuItem>
                  </Select>
                </FormControl>
              </Box>
              {trendsLoading ? (
                <LinearProgress />
              ) : rateTrends && rateTrends.length > 0 ? (
                <ResponsiveContainer width="100%" height={300}>
                  <LineChart data={rateTrends}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="year" tick={{ fontSize: 11 }} />
                    <YAxis tick={{ fontSize: 11 }} />
                    <Tooltip />
                    <Legend />
                    <Line type="monotone" dataKey="avg_rate" stroke="#1565c0" name="Avg Rate" />
                    <Line type="monotone" dataKey="growth_pct" stroke="#ef6c00" name="Growth %" />
                  </LineChart>
                </ResponsiveContainer>
              ) : (
                <Typography variant="body2" color="text.secondary" sx={{ py: 4, textAlign: 'center' }}>
                  No rate trend data available
                </Typography>
              )}
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Box>
  );
};

export default AnalyticsPage;

```

### File: `frontend/src/pages/auth/LoginPage.tsx`

```tsx
import React, { useState } from 'react';
import {
  Typography,
  TextField,
  Button,
  Box,
  Alert,
  CircularProgress,
  Paper,
  Stack,
  alpha,
  useTheme,
  IconButton,
  InputAdornment,
} from '@mui/material';
import { 
  Visibility, 
  VisibilityOff, 
  AccountBalance as Logo,
  LockOutlined as LockIcon,
  PersonOutline as UserIcon,
} from '@mui/icons-material';
import { useNavigate, useLocation } from 'react-router-dom';
import { useAuthStore } from '../../stores/authStore';

const LoginPage: React.FC = () => {
  const theme = useTheme();
  const navigate = useNavigate();
  const location = useLocation();
  const { login } = useAuthStore();
  
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [showPassword, setShowPassword] = useState(false);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const from = (location.state as { from?: { pathname: string } })?.from?.pathname || '/dashboard';

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      await login(username, password);
      navigate(from, { replace: true });
    } catch (err: unknown) {
      const axiosErr = err as { response?: { data?: { detail?: string; error?: string } } };
      setError(axiosErr?.response?.data?.detail || axiosErr?.response?.data?.error || 'Invalid credentials');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Box sx={{ display: 'flex', minHeight: '100vh', backgroundColor: '#f8fafc' }}>
      {/* Left Side: Branding / Info */}
      <Box 
        sx={{ 
          flex: 1, 
          display: { xs: 'none', lg: 'flex' }, 
          flexDirection: 'column',
          justifyContent: 'center',
          alignItems: 'center',
          background: 'linear-gradient(135deg, #0f172a 0%, #1e293b 100%)',
          color: 'white',
          p: 8,
          position: 'relative',
          overflow: 'hidden'
        }}
      >
        {/* Abstract Background Elements */}
        <Box sx={{ position: 'absolute', top: -100, right: -100, width: 400, height: 400, borderRadius: '50%', backgroundColor: alpha('#2563eb', 0.1) }} />
        <Box sx={{ position: 'absolute', bottom: -50, left: -50, width: 300, height: 300, borderRadius: '50%', backgroundColor: alpha('#6366f1', 0.1) }} />
        
        <Box sx={{ position: 'relative', zIndex: 1, maxWidth: 500 }}>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 2, mb: 4 }}>
            <Box sx={{ p: 1.5, borderRadius: 2, backgroundColor: 'primary.main', boxShadow: '0 0 20px rgba(37,99,235,0.4)' }}>
              <Logo sx={{ fontSize: 40 }} />
            </Box>
            <Typography variant="h3" sx={{ fontWeight: 900, letterSpacing: '-0.03em' }}>InfraLedger</Typography>
          </Box>
          <Typography variant="h4" sx={{ fontWeight: 700, mb: 2, lineHeight: 1.2 }}>Engineering Governance for the Modern World.</Typography>
          <Typography variant="body1" sx={{ color: 'rgba(255,255,255,0.6)', mb: 6, lineHeight: 1.6 }}>
            Consolidating Public Works datasets into verifiable, audit-ready intelligence. Standardize your Schedule of Rates, automate estimate creation, and govern your tenders with cryptographic integrity.
          </Typography>
          
          <Stack spacing={3}>
            {[
              'Layout-Aware PDF Ingestion (A2C)',
              'Multi-Tenant Estimate Governance',
              'Comparative Bid Evaluation',
              'Automated RA Bill Generation'
            ].map((feature) => (
              <Box key={feature} sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                <Box sx={{ width: 8, height: 8, borderRadius: '50%', backgroundColor: 'primary.main' }} />
                <Typography variant="subtitle2" sx={{ fontWeight: 600 }}>{feature}</Typography>
              </Box>
            ))}
          </Stack>
        </Box>
        
        <Box sx={{ position: 'absolute', bottom: 40, left: 40, right: 40, display: 'flex', justifyContent: 'space-between' }}>
          <Typography variant="caption" sx={{ color: 'rgba(255,255,255,0.4)' }}>© 2026 InfraLedger Elite A2C</Typography>
          <Typography variant="caption" sx={{ color: 'rgba(255,255,255,0.4)' }}>v3.1 Production</Typography>
        </Box>
      </Box>

      {/* Right Side: Login Form */}
      <Box 
        sx={{ 
          width: { xs: '100%', lg: 600 }, 
          display: 'flex', 
          flexDirection: 'column',
          justifyContent: 'center',
          p: { xs: 4, md: 10 },
          backgroundColor: 'white'
        }}
      >
        <Box sx={{ maxWidth: 400, mx: 'auto', width: '100%' }}>
          <Box sx={{ mb: 6 }}>
            <Typography variant="h4" sx={{ fontWeight: 800, color: '#0f172a', mb: 1, letterSpacing: '-0.02em' }}>Welcome Back</Typography>
            <Typography variant="body2" color="text.secondary">Enter your credentials to access the ERP dashboard</Typography>
          </Box>

          {error && (
            <Alert severity="error" sx={{ mb: 4, borderRadius: 2 }}>
              {error}
            </Alert>
          )}

          <form onSubmit={handleSubmit}>
            <Stack spacing={3}>
              <Box>
                <Typography variant="caption" sx={{ fontWeight: 700, mb: 1, display: 'block', color: 'slate.500', textTransform: 'uppercase', letterSpacing: '0.05em' }}>
                  Username
                </Typography>
                <TextField
                  fullWidth
                  placeholder="admin@organization.gov"
                  value={username}
                  onChange={(e) => setUsername(e.target.value)}
                  autoFocus
                  required
                  InputProps={{
                    startAdornment: (
                      <InputAdornment position="start">
                        <UserIcon sx={{ color: 'text.disabled', fontSize: 20 }} />
                      </InputAdornment>
                    ),
                  }}
                />
              </Box>

              <Box>
                <Typography variant="caption" sx={{ fontWeight: 700, mb: 1, display: 'block', color: 'slate.500', textTransform: 'uppercase', letterSpacing: '0.05em' }}>
                  Password
                </Typography>
                <TextField
                  fullWidth
                  type={showPassword ? 'text' : 'password'}
                  placeholder="••••••••"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  required
                  InputProps={{
                    startAdornment: (
                      <InputAdornment position="start">
                        <LockIcon sx={{ color: 'text.disabled', fontSize: 20 }} />
                      </InputAdornment>
                    ),
                    endAdornment: (
                      <InputAdornment position="end">
                        <IconButton size="small" onClick={() => setShowPassword(!showPassword)}>
                          {showPassword ? <VisibilityOff fontSize="small" /> : <Visibility fontSize="small" />}
                        </IconButton>
                      </InputAdornment>
                    )
                  }}
                />
              </Box>

              <Box sx={{ display: 'flex', justifyContent: 'flex-end' }}>
                <Button variant="text" size="small" sx={{ color: 'primary.main', fontWeight: 600 }}>Forgot Password?</Button>
              </Box>

              <Button
                type="submit"
                fullWidth
                variant="contained"
                size="large"
                disabled={loading}
                sx={{ 
                  py: 1.5, 
                  fontSize: '1rem', 
                  fontWeight: 700, 
                  borderRadius: 2.5,
                  boxShadow: '0 10px 15px -3px rgba(37,99,235,0.3)',
                  mt: 2
                }}
              >
                {loading ? <CircularProgress size={24} color="inherit" /> : 'Sign into Dashboard'}
              </Button>
            </Stack>
          </form>

          <Box sx={{ mt: 8, textAlign: 'center' }}>
            <Typography variant="caption" color="text.secondary">
              Problems logging in? Contact your administrator or <Button variant="text" size="small" sx={{ fontWeight: 700, p: 0, minWidth: 0, ml: 0.5 }}>Support</Button>
            </Typography>
          </Box>
        </Box>
      </Box>
    </Box>
  );
};

export default LoginPage;

```

### File: `frontend/src/pages/billing/MeasurementBookPage.tsx`

```tsx
import React, { useState } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Button,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  TextField,
  Stack,
  Alert,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  IconButton,
} from '@mui/material';
import { Delete as DeleteIcon } from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { billingApi } from '../../services/billingApi';
import { tenderApi } from '../../services/tenderApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import type { MeasurementBook, WorkOrder } from '../../types/billing';

interface MBItemEntry {
  work_order_item_id: number;
  current_quantity: number;
  location: string;
  item_number: string;
  description: string;
  unit: string;
  estimated_quantity: number;
  previous_billed: number;
}

const MeasurementBookPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [selectedWorkOrderId, setSelectedWorkOrderId] = useState<number | null>(null);
  const [mbItems, setMbItems] = useState<MBItemEntry[]>([]);
  const [showCreateForm, setShowCreateForm] = useState(false);

  const { data: workOrders } = useQuery({
    queryKey: ['work-orders'],
    queryFn: () => tenderApi.getWorkOrders({ limit: 50 }),
  });

  const { data: measurementBooks, isLoading } = useQuery({
    queryKey: ['measurement-books'],
    queryFn: () => billingApi.getMeasurementBooks({ limit: 50 }),
  });

  const createMBMutation = useMutation({
    mutationFn: () => {
      if (!selectedWorkOrderId) throw new Error('Select a work order');
      return billingApi.createMeasurementBook(selectedWorkOrderId, {
        period_from: new Date().toISOString().split('T')[0],
        period_to: new Date().toISOString().split('T')[0],
        items: mbItems.map((item) => ({
          work_order_item_id: item.work_order_item_id,
          current_quantity: item.current_quantity,
          location: item.location,
        })),
      });
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['measurement-books'] });
      setShowCreateForm(false);
      setMbItems([]);
    },
  });

  const mbColumns = [
    { id: 'mb_number', label: 'MB #', width: 140 },
    { id: 'work_order', label: 'Work Order', width: 120 },
    {
      id: 'total_amount',
      label: 'Amount',
      align: 'right' as const,
      width: 130,
      render: (row: MeasurementBook) => `₹${(row.total_amount || 0).toLocaleString()}`,
    },
    {
      id: 'status',
      label: 'Status',
      width: 110,
      render: (row: MeasurementBook) => <StatusChip status={row.status} />,
    },
    {
      id: 'mb_date',
      label: 'Date',
      width: 120,
      render: (row: MeasurementBook) =>
        row.mb_date ? new Date(row.mb_date).toLocaleDateString() : '—',
    },
  ];

  const handleQuantityChange = (index: number, value: number) => {
    setMbItems((prev) =>
      prev.map((item, i) => {
        if (i !== index) return item;
        return {
          ...item,
          current_quantity: value,
        };
      })
    );
  };

  return (
    <Box>
      <PageHeader
        title="Measurement Books"
        subtitle="Create and manage measurement books for work orders"
        breadcrumbs={[{ label: 'Billing' }, { label: 'Measurement Books' }]}
        actions={
          <Button variant="contained" onClick={() => setShowCreateForm(true)}>
            Create MB
          </Button>
        }
      />

      {showCreateForm && (
        <Card variant="outlined" sx={{ mb: 3 }}>
          <CardContent>
            <Typography variant="subtitle2" gutterBottom>Create Measurement Book</Typography>

            <FormControl size="small" fullWidth sx={{ mb: 2, mt: 1 }}>
              <InputLabel>Select Work Order</InputLabel>
              <Select
                value={selectedWorkOrderId ?? ''}
                label="Select Work Order"
                onChange={(e) => setSelectedWorkOrderId(Number(e.target.value))}
              >
                {(workOrders || []).map((wo: WorkOrder) => (
                  <MenuItem key={wo.id} value={wo.id}>
                    {wo.work_order_number} — ₹{(wo.work_order_amount || 0).toLocaleString()}
                  </MenuItem>
                ))}
              </Select>
            </FormControl>

            {mbItems.length > 0 && (
              <TableContainer component={Paper} variant="outlined" sx={{ mb: 2 }}>
                <Table size="small">
                  <TableHead>
                    <TableRow>
                      <TableCell>Item</TableCell>
                      <TableCell>Unit</TableCell>
                      <TableCell align="right">Est. Qty</TableCell>
                      <TableCell align="right">Prev. Billed</TableCell>
                      <TableCell align="right">Current Qty</TableCell>
                      <TableCell align="right">Cumulative</TableCell>
                      <TableCell width={40} />
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {mbItems.map((item, idx) => {
                      const cumulative = item.previous_billed + item.current_quantity;
                      const isOverbilling = cumulative > item.estimated_quantity;
                      return (
                        <TableRow key={idx} sx={{ bgcolor: isOverbilling ? '#fff8e1' : undefined }}>
                          <TableCell>{item.description}</TableCell>
                          <TableCell>{item.unit}</TableCell>
                          <TableCell align="right">{item.estimated_quantity}</TableCell>
                          <TableCell align="right">{item.previous_billed}</TableCell>
                          <TableCell>
                            <TextField
                              size="small"
                              type="number"
                              variant="standard"
                              value={item.current_quantity}
                              onChange={(e) => handleQuantityChange(idx, Number(e.target.value))}
                              sx={{ width: 80 }}
                              inputProps={{ style: { textAlign: 'right' }, min: 0.001, step: 0.001 }}
                              error={isOverbilling}
                            />
                          </TableCell>
                          <TableCell align="right">
                            <Typography
                              variant="body2"
                              color={isOverbilling ? 'error' : 'text.primary'}
                              fontWeight={isOverbilling ? 600 : 400}
                            >
                              {cumulative.toFixed(3)}
                            </Typography>
                          </TableCell>
                          <TableCell>
                            <IconButton size="small" onClick={() => setMbItems((prev) => prev.filter((_, i) => i !== idx))}>
                              <DeleteIcon fontSize="small" />
                            </IconButton>
                          </TableCell>
                        </TableRow>
                      );
                    })}
                  </TableBody>
                </Table>
              </TableContainer>
            )}

            {mbItems.some((item) => item.previous_billed + item.current_quantity > item.estimated_quantity) && (
              <Alert severity="error" sx={{ mb: 2 }}>
                Over-billing detected! Cumulative quantity exceeds estimated quantity for one or more items.
              </Alert>
            )}

            <Stack direction="row" spacing={1}>
              <Button
                variant="contained"
                onClick={() => createMBMutation.mutate()}
                disabled={
                  !selectedWorkOrderId ||
                  mbItems.length === 0 ||
                  mbItems.some((item) => item.current_quantity <= 0) ||
                  createMBMutation.isPending
                }
              >
                {createMBMutation.isPending ? 'Creating...' : 'Create Measurement Book'}
              </Button>
              <Button variant="outlined" onClick={() => setShowCreateForm(false)}>
                Cancel
              </Button>
            </Stack>
          </CardContent>
        </Card>
      )}

      {isLoading ? (
        <LoadingState />
      ) : (
        <DataTable
          columns={mbColumns}
          data={measurementBooks || []}
          keyExtractor={(row) => row.id}
        />
      )}
    </Box>
  );
};

export default MeasurementBookPage;

```

### File: `frontend/src/pages/billing/RABillPage.tsx`

```tsx
import React, { useState } from 'react';
import {
  Box,
  Card,
  Typography,
  Button,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Stack,
  Alert,
} from '@mui/material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { billingApi } from '../../services/billingApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import type { RABill } from '../../types/billing';

const RABillPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [selectedMBId, setSelectedMBId] = useState<number | null>(null);

  const { data: raBills, isLoading } = useQuery({
    queryKey: ['ra-bills'],
    queryFn: () => billingApi.getRABills({ limit: 100 }),
  });

  const { data: measurementBooks } = useQuery({
    queryKey: ['mbs-for-ra'],
    queryFn: () => billingApi.getMeasurementBooks({ limit: 50 }),
  });

  const createRABillMutation = useMutation({
    mutationFn: () => {
      if (!selectedMBId) throw new Error('Select a measurement book');
      return billingApi.createRABill(selectedMBId);
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['ra-bills'] });
      setSelectedMBId(null);
    },
  });

  const columns = [
    { id: 'ra_bill_number', label: 'RA Bill #', width: 140 },
    { id: 'bill_period', label: 'Period', minWidth: 180, render: (row: RABill) => row.period_from && row.period_to ? `${row.period_from} to ${row.period_to}` : '—' },
    {
      id: 'gross_amount',
      label: 'Gross',
      align: 'right' as const,
      width: 120,
      render: (row: RABill) => `₹${(row.gross_amount || 0).toLocaleString()}`,
    },
    {
      id: 'deductions',
      label: 'Deductions',
      align: 'right' as const,
      width: 120,
      render: (row: RABill) => `₹${(row.deductions || 0).toLocaleString()}`,
    },
    {
      id: 'net_amount',
      label: 'Net Payable',
      align: 'right' as const,
      width: 130,
      render: (row: RABill) => (
        <Typography fontWeight={600} color="primary">
          ₹{(row.net_amount || 0).toLocaleString()}
        </Typography>
      ),
    },
    {
      id: 'status',
      label: 'Status',
      width: 110,
      render: (row: RABill) => <StatusChip status={row.status} />,
    },
  ];

  const approvedMBs = measurementBooks?.filter((mb) => mb.status === 'approved') || [];

  return (
    <Box>
      <PageHeader
        title="RA Bills"
        subtitle="Create Running Account bills from approved measurement books"
        breadcrumbs={[{ label: 'Billing' }, { label: 'RA Bills' }]}
        actions={
          <FormControl size="small" sx={{ minWidth: 250 }}>
            <InputLabel>Create from MB</InputLabel>
            <Select
              value={selectedMBId ?? ''}
              label="Create from MB"
              onChange={(e) => setSelectedMBId(Number(e.target.value))}
            >
              {approvedMBs.map((mb) => (
                <MenuItem key={mb.id} value={mb.id}>
                  {mb.mb_number} — ₹{(mb.total_amount || 0).toLocaleString()}
                </MenuItem>
              ))}
            </Select>
          </FormControl>
        }
      />

      {selectedMBId && (
        <Card variant="outlined" sx={{ mb: 2, p: 2 }}>
          <Stack direction="row" spacing={2} alignItems="center">
            <Typography variant="body2">
              Create RA Bill from selected measurement book?
            </Typography>
            <Button
              variant="contained"
              size="small"
              onClick={() => createRABillMutation.mutate()}
              disabled={createRABillMutation.isPending}
            >
              {createRABillMutation.isPending ? 'Creating...' : 'Create RA Bill'}
            </Button>
            <Button variant="outlined" size="small" onClick={() => setSelectedMBId(null)}>
              Cancel
            </Button>
          </Stack>
        </Card>
      )}

      {createRABillMutation.isSuccess && (
        <Alert severity="success" sx={{ mb: 2 }}>
          RA Bill created successfully.
        </Alert>
      )}

      {isLoading ? (
        <LoadingState />
      ) : (
        <DataTable
          columns={columns}
          data={raBills || []}
          keyExtractor={(row) => row.id}
        />
      )}
    </Box>
  );
};

export default RABillPage;

```

### File: `frontend/src/pages/dashboard/DashboardPage.tsx`

```tsx
import React from 'react';
import { 
  Box, 
  Grid, 
  Card, 
  CardContent, 
  Typography, 
  Button, 
  Stack, 
  alpha, 
  useTheme, 
  Divider, 
  Avatar,
  List,
  ListItemButton,
  ListItemIcon,
  ListItemText,
} from '@mui/material';
import {
  GavelOutlined as TenderIcon,
  CalculateOutlined as EstimateIcon,
  LayersOutlined as SSRIcon,
  BusinessOutlined as BusinessIcon,
  ArrowForward as ArrowIcon,
  Add as AddIcon,
  NotificationsOutlined as ActivityIcon,
  TrendingUp as TrendUpIcon,
  AccountTreeOutlined as WorkflowIcon,
} from '@mui/icons-material';
import { useQuery } from '@tanstack/react-query';
import { useNavigate } from 'react-router-dom';
import { 
  AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
  BarChart, Bar, Cell, Legend
} from 'recharts';
import { analyticsApi } from '../../services/analyticsApi';
import PageHeader from '../../components/common/PageHeader';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';

const StatCard: React.FC<{
  title: string;
  value: string | number;
  icon: React.ReactElement;
  color: string;
  trend?: string;
}> = ({ title, value, icon, color, trend }) => (
  <Card sx={{ border: 'none', boxShadow: (theme) => theme.shadows[2], borderRadius: 4 }}>
    <CardContent sx={{ p: 3 }}>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 2 }}>
        <Box sx={{ 
          width: 48, 
          height: 48, 
          borderRadius: 3, 
          backgroundColor: alpha(color, 0.1), 
          color: color,
          display: 'flex', 
          alignItems: 'center', 
          justifyContent: 'center' 
        }}>
          {icon}
        </Box>
        {trend && (
          <Box sx={{ 
            display: 'flex', 
            alignItems: 'center', 
            height: 24, 
            px: 1, 
            borderRadius: 1, 
            backgroundColor: alpha('#10b981', 0.1), 
            color: '#10b981' 
          }}>
            <TrendUpIcon sx={{ fontSize: 14, mr: 0.5 }} />
            <Typography variant="caption" sx={{ fontWeight: 700 }}>{trend}</Typography>
          </Box>
        )}
      </Box>
      <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 600, textTransform: 'uppercase', letterSpacing: '0.05em' }}>
        {title}
      </Typography>
      <Typography variant="h4" sx={{ fontWeight: 800, mt: 0.5 }}>
        {value}
      </Typography>
    </CardContent>
  </Card>
);

const DashboardPage: React.FC = () => {
  const theme = useTheme();
  const navigate = useNavigate();
  const { data: stats, isLoading, isError, refetch } = useQuery({
    queryKey: ['dashboard-stats'],
    queryFn: analyticsApi.getDashboardStats,
  });

  if (isLoading) return <LoadingState />;
  if (isError) return <ErrorState onRetry={refetch} />;

  // Mock data for Recharts
  const chartData = [
    { name: 'Jan', value: 400 },
    { name: 'Feb', value: 300 },
    { name: 'Mar', value: 600 },
    { name: 'Apr', value: 800 },
    { name: 'May', value: 500 },
    { name: 'Jun', value: 900 },
  ];

  const budgetData = [
    { name: 'Project A', budget: 4000, actual: 2400 },
    { name: 'Project B', budget: 3000, actual: 1398 },
    { name: 'Project C', budget: 2000, actual: 9800 },
    { name: 'Project D', budget: 2780, actual: 3908 },
    { name: 'Project E', budget: 1890, actual: 4800 },
  ];

  return (
    <Box>
      <PageHeader
        title="Command Center"
        subtitle="Infrastructure governance and operational intelligence dashboard"
        actions={
          <Button 
            variant="contained" 
            startIcon={<AddIcon />} 
            onClick={() => navigate('/estimates/create')}
            sx={{ borderRadius: 2 }}
          >
            New Estimate
          </Button>
        }
      />

      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard title="Active Tenders" value={stats?.tenders ?? 0} icon={<TenderIcon />} color="#2563eb" trend="+12%" />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard title="Project Estimates" value={stats?.estimates ?? 0} icon={<EstimateIcon />} color="#8b5cf6" trend="+5%" />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard title="SSR Versions" value={stats?.active_ssr_versions ?? 0} icon={<SSRIcon />} color="#0ea5e9" />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard title="Organizations" value={stats?.tenants ?? 0} icon={<BusinessIcon />} color="#10b981" />
        </Grid>
      </Grid>

      <Grid container spacing={3}>
        <Grid item xs={12} lg={8}>
          <Card sx={{ borderRadius: 4, border: 'none', boxShadow: (theme) => theme.shadows[2], mb: 3 }}>
            <Box sx={{ p: 3, borderBottom: '1px solid #e2e8f0', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <Typography variant="h6" sx={{ fontWeight: 800 }}>Financial Trends</Typography>
              <Typography variant="caption" color="text.secondary">Estimates Volume (FY 2024)</Typography>
            </Box>
            <CardContent sx={{ height: 300, pt: 3 }}>
              <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={chartData}>
                  <defs>
                    <linearGradient id="colorVal" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="5%" stopColor={theme.palette.primary.main} stopOpacity={0.3}/>
                      <stop offset="95%" stopColor={theme.palette.primary.main} stopOpacity={0}/>
                    </linearGradient>
                  </defs>
                  <XAxis dataKey="name" axisLine={false} tickLine={false} tick={{ fontSize: 12, fill: '#64748b' }} />
                  <YAxis hide />
                  <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#f1f5f9" />
                  <Tooltip 
                    contentStyle={{ borderRadius: 8, border: 'none', boxShadow: '0 4px 12px rgba(0,0,0,0.1)' }}
                  />
                  <Area type="monotone" dataKey="value" stroke={theme.palette.primary.main} strokeWidth={3} fillOpacity={1} fill="url(#colorVal)" />
                </AreaChart>
              </ResponsiveContainer>
            </CardContent>
          </Card>

          <Card sx={{ borderRadius: 4, border: 'none', boxShadow: (theme) => theme.shadows[2] }}>
            <Box sx={{ p: 3, borderBottom: '1px solid #e2e8f0' }}>
              <Typography variant="h6" sx={{ fontWeight: 800 }}>Budget Allocation</Typography>
            </Box>
            <CardContent sx={{ height: 300, pt: 3 }}>
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={budgetData}>
                  <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#f1f5f9" />
                  <XAxis dataKey="name" axisLine={false} tickLine={false} tick={{ fontSize: 12, fill: '#64748b' }} />
                  <YAxis axisLine={false} tickLine={false} tick={{ fontSize: 12, fill: '#64748b' }} />
                  <Tooltip contentStyle={{ borderRadius: 8, border: 'none', boxShadow: '0 4px 12px rgba(0,0,0,0.1)' }} />
                  <Bar dataKey="budget" fill={theme.palette.primary.main} radius={[4, 4, 0, 0]} />
                  <Bar dataKey="actual" fill={theme.palette.secondary.main} radius={[4, 4, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} lg={4}>
          <Stack spacing={3}>
            <Card sx={{ borderRadius: 4, border: 'none', boxShadow: (theme) => theme.shadows[2] }}>
              <Box sx={{ p: 3, borderBottom: '1px solid #e2e8f0' }}>
                <Typography variant="h6" sx={{ fontWeight: 800 }}>Quick Actions</Typography>
              </Box>
              <CardContent sx={{ p: 2 }}>
                {[
                  { label: 'Ingest New SSR', icon: <SSRIcon />, path: '/ssr/upload', color: '#0ea5e9' },
                  { label: 'Create Estimate', icon: <EstimateIcon />, path: '/estimates/create', color: '#8b5cf6' },
                  { label: 'Manage Tenders', icon: <TenderIcon />, path: '/tenders', color: '#2563eb' },
                  { label: 'Workflows', icon: <WorkflowIcon />, path: '/workflow', color: '#10b981' },
                ].map((action) => (
                  <ListItemButton
                    key={action.path}
                    onClick={() => navigate(action.path)}
                    sx={{ borderRadius: 2, mb: 1, py: 1.5 }}
                  >
                    <ListItemIcon sx={{ minWidth: 40, color: action.color }}>{action.icon}</ListItemIcon>
                    <ListItemText primary={action.label} primaryTypographyProps={{ variant: 'body2', fontWeight: 600 }} />
                    <ArrowIcon sx={{ fontSize: 16, color: 'text.disabled' }} />
                  </ListItemButton>
                ))}
              </CardContent>
            </Card>

            <Card sx={{ borderRadius: 4, border: 'none', boxShadow: (theme) => theme.shadows[2] }}>
              <Box sx={{ p: 3, borderBottom: '1px solid #e2e8f0', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <Typography variant="h6" sx={{ fontWeight: 800 }}>Recent Activity</Typography>
                <ActivityIcon sx={{ fontSize: 20, color: 'text.secondary' }} />
              </Box>
              <CardContent sx={{ p: 0 }}>
                <List sx={{ p: 0 }}>
                  {[
                    { user: 'Abhay', action: 'Uploaded PWD Garden SSR', time: '10m ago' },
                    { user: 'System', action: 'Sync to DuckDB completed', time: '1h ago' },
                    { user: 'Reviewer', action: 'Approved Estimate #412', time: '2h ago' },
                    { user: 'Admin', action: 'New organization added', time: '5h ago' },
                  ].map((act, i) => (
                    <Box key={i}>
                      <Box sx={{ px: 3, py: 2, display: 'flex', gap: 2, alignItems: 'center' }}>
                        <Avatar sx={{ width: 32, height: 32, fontSize: '0.8rem', bgcolor: 'primary.main' }}>{act.user[0]}</Avatar>
                        <Box sx={{ flexGrow: 1 }}>
                          <Typography variant="body2" sx={{ fontWeight: 600 }}>{act.user}</Typography>
                          <Typography variant="caption" color="text.secondary">{act.action}</Typography>
                        </Box>
                        <Typography variant="caption" color="text.disabled">{act.time}</Typography>
                      </Box>
                      {i < 3 && <Divider sx={{ mx: 3 }} />}
                    </Box>
                  ))}
                </List>
                <Box sx={{ p: 2, textAlign: 'center' }}>
                  <Button size="small" sx={{ fontWeight: 700 }}>View All Activity</Button>
                </Box>
              </CardContent>
            </Card>
          </Stack>
        </Grid>
      </Grid>
    </Box>
  );
};

export default DashboardPage;

```

### File: `frontend/src/pages/documents/DocumentsPage.tsx`

```tsx
import React, { useState, useCallback } from 'react';
import {
  Box,
  Card,
  Button,
  LinearProgress,
  Alert,
} from '@mui/material';
import { CloudUpload as UploadIcon } from '@mui/icons-material';
import { useMutation } from '@tanstack/react-query';
import { documentApi } from '../../services/documentApi';
import PageHeader from '../../components/common/PageHeader';

const DocumentsPage: React.FC = () => {
  const [uploadStatus, setUploadStatus] = useState<string | null>(null);

  const uploadMutation = useMutation({
    mutationFn: async (file: File) => {
      setUploadStatus('uploading');
      const result = await documentApi.uploadDocument(file);
      setUploadStatus('uploaded');
      return result;
    },
    onSuccess: () => {
      setTimeout(() => setUploadStatus(null), 5000);
    },
    onError: () => {
      setUploadStatus('error');
    },
  });

  const handleFileSelect = useCallback((e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      uploadMutation.mutate(file);
    }
  }, [uploadMutation]);

  return (
    <Box>
      <PageHeader
        title="Documents"
        subtitle="Upload and manage project documents"
      />

      <Card variant="outlined" sx={{ p: 3, textAlign: 'center' }}>
        <Button
          variant="outlined"
          component="label"
          startIcon={<UploadIcon />}
          sx={{ height: 120, width: '100%', maxWidth: 400, border: '2px dashed', borderColor: 'divider' }}
          disabled={uploadMutation.isPending}
        >
          {uploadMutation.isPending ? 'Uploading...' : 'Click to upload a document (PDF)'}
          <input type="file" hidden accept=".pdf" onChange={handleFileSelect} />
        </Button>

        {uploadMutation.isPending && <LinearProgress sx={{ mt: 2, maxWidth: 400, mx: 'auto' }} />}

        {uploadStatus === 'uploaded' && (
          <Alert severity="success" sx={{ mt: 2, maxWidth: 400, mx: 'auto' }}>
            Document uploaded and processing started.
          </Alert>
        )}

        {uploadStatus === 'error' && (
          <Alert severity="error" sx={{ mt: 2, maxWidth: 400, mx: 'auto' }}>
            Upload failed. Please try again.
          </Alert>
        )}
      </Card>
    </Box>
  );
};

export default DocumentsPage;

```

### File: `frontend/src/pages/estimates/EstimateDetailPage.tsx`

```tsx
import React, { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  Stack,
  Button,
  Alert,
  Divider,
  Paper,
  alpha,
  IconButton,
  Tooltip,
  Chip,
} from '@mui/material';
import { 
  Lock as LockIcon, 
  ArrowBack as BackIcon, 
  PrintOutlined as PrintIcon,
  ShareOutlined as ShareIcon,
  HistoryOutlined as HistoryIcon,
  VerifiedUserOutlined as VerifiedIcon,
  DescriptionOutlined as DocIcon,
  LocalShippingOutlined as LogisticsIcon,
  AccountTreeOutlined as WorkflowIcon,
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { estimateApi } from '../../services/estimateApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';
import ConfirmDialog from '../../components/common/ConfirmDialog';
import type { ProjectEstimate, BOQItem } from '../../types/estimate';

const EstimateDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const [lockDialogOpen, setLockDialogOpen] = useState(false);

  const { data: estimate, isLoading, isError, refetch } = useQuery({
    queryKey: ['estimate', id],
    queryFn: () => estimateApi.getEstimate(Number(id)),
    enabled: !!id,
  });

  const lockMutation = useMutation({
    mutationFn: () =>
      estimateApi.lockEstimate(Number(id), 'EE', 'Locking estimate after approval'),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['estimate', id] });
      setLockDialogOpen(false);
    },
  });

  if (isLoading) return <LoadingState />;
  if (isError || !estimate) return <ErrorState onRetry={() => refetch()} />;

  const boqColumns = [
    { id: 'item_number', label: 'Item #', width: 80, render: (row: BOQItem) => <Typography variant="caption" sx={{ fontWeight: 700 }}>{row.item_number}</Typography> },
    { id: 'description', label: 'Description', minWidth: 350, render: (row: BOQItem) => <Typography variant="body2" sx={{ fontSize: '0.8125rem' }}>{row.description}</Typography> },
    { id: 'unit', label: 'Unit', width: 80 },
    { id: 'rate', label: 'Rate', align: 'right' as const, width: 120, render: (row: BOQItem) => <Typography variant="body2" sx={{ fontWeight: 600 }}>₹{row.rate?.toLocaleString()}</Typography> },
    { id: 'quantity', label: 'Quantity', align: 'right' as const, width: 100, render: (row: BOQItem) => <Typography variant="body2" sx={{ fontWeight: 600 }}>{row.quantity}</Typography> },
    { id: 'total_amount', label: 'Line Total', align: 'right' as const, width: 140, render: (row: BOQItem) => <Typography variant="body2" sx={{ fontWeight: 800, color: 'primary.main' }}>₹{row.total_amount?.toLocaleString()}</Typography> },
    {
      id: 'is_ssr_based',
      label: 'Origin',
      width: 100,
      render: (row: BOQItem) => row.is_ssr_based ? (
        <Chip label="SSR Master" size="small" sx={{ fontSize: '0.625rem', fontWeight: 800, backgroundColor: alpha('#2563eb', 0.1), color: 'primary.main' }} />
      ) : (
        <Chip label="Manual" size="small" sx={{ fontSize: '0.625rem', fontWeight: 800 }} />
      ),
    },
  ];

  return (
    <Box>
      <PageHeader
        title={estimate.title}
        subtitle={`System ID: ${estimate.estimate_number} • Revision: v${estimate.version}`}
        breadcrumbs={[
          { label: 'Estimates', href: '/estimates' },
          { label: estimate.estimate_number },
        ]}
        actions={
          <Stack direction="row" spacing={1.5}>
            <Tooltip title="Export PDF">
              <IconButton size="small"><PrintIcon fontSize="small" /></IconButton>
            </Tooltip>
            <Tooltip title="Share Link">
              <IconButton size="small"><ShareIcon fontSize="small" /></IconButton>
            </Tooltip>
            {!estimate.is_locked && estimate.status === 'approved' && (
              <Button
                variant="contained"
                startIcon={<LockIcon />}
                onClick={() => setLockDialogOpen(true)}
                sx={{ borderRadius: 2 }}
              >
                Promote to Ledger
              </Button>
            )}
            <Button
              variant="outlined"
              startIcon={<BackIcon />}
              onClick={() => navigate('/estimates')}
              sx={{ borderRadius: 2 }}
            >
              Exit
            </Button>
          </Stack>
        }
      />

      {estimate.is_locked && (
        <Alert 
          severity="success" 
          icon={<VerifiedIcon />}
          sx={{ mb: 4, borderRadius: 3, border: '1px solid', borderColor: 'success.light' }}
        >
          <strong>Governance Active:</strong> This estimate is cryptographically locked in the InfraLedger. Any modifications require a formal revision chain.
        </Alert>
      )}

      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} lg={8}>
          <Paper variant="outlined" sx={{ borderRadius: 4, overflow: 'hidden' }}>
            <Box sx={{ p: 3, borderBottom: '1px solid #e2e8f0', backgroundColor: '#f8fafc', display: 'flex', alignItems: 'center', gap: 1.5 }}>
              <DocIcon color="primary" fontSize="small" />
              <Typography variant="subtitle2" sx={{ fontWeight: 800 }}>Project Specification</Typography>
            </Box>
            <CardContent sx={{ p: 3 }}>
              <Grid container spacing={4}>
                <Grid item xs={12} md={6}>
                  <Stack spacing={2.5}>
                    <Box>
                      <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, textTransform: 'uppercase' }}>Departmental Jurisdiction</Typography>
                      <Typography variant="body1" sx={{ fontWeight: 600 }}>{estimate.department || '—'}</Typography>
                    </Box>
                    <Box>
                      <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, textTransform: 'uppercase' }}>Site Location</Typography>
                      <Typography variant="body1" sx={{ fontWeight: 600 }}>{estimate.location || '—'}</Typography>
                    </Box>
                  </Stack>
                </Grid>
                <Grid item xs={12} md={6}>
                  <Stack spacing={2.5}>
                    <Box>
                      <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, textTransform: 'uppercase' }}>Execution Authority</Typography>
                      <Typography variant="body1" sx={{ fontWeight: 600 }}>{estimate.estimate_type} - Public Works</Typography>
                    </Box>
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                       <Box>
                        <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, textTransform: 'uppercase' }}>Current Status</Typography>
                        <Box sx={{ mt: 0.5 }}>
                          <StatusChip status={estimate.status} label={estimate.status_display} />
                        </Box>
                      </Box>
                      <Divider orientation="vertical" flexItem sx={{ height: 40, my: 'auto' }} />
                      <Box>
                        <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, textTransform: 'uppercase' }}>Ledger Lock</Typography>
                        <Typography variant="body1" sx={{ fontWeight: 800, color: estimate.is_locked ? 'success.main' : 'warning.main' }}>
                          {estimate.is_locked ? 'VERIFIED' : 'PENDING'}
                        </Typography>
                      </Box>
                    </Box>
                  </Stack>
                </Grid>
              </Grid>
            </CardContent>
          </Paper>
        </Grid>

        <Grid item xs={12} lg={4}>
          <Paper variant="outlined" sx={{ borderRadius: 4, overflow: 'hidden', height: '100%' }}>
             <Box sx={{ p: 3, borderBottom: '1px solid #e2e8f0', backgroundColor: '#f8fafc', display: 'flex', alignItems: 'center', gap: 1.5 }}>
              <HistoryIcon color="primary" fontSize="small" />
              <Typography variant="subtitle2" sx={{ fontWeight: 800 }}>Financial Summary</Typography>
            </Box>
            <CardContent sx={{ p: 3 }}>
              <Stack spacing={2}>
                {[
                  { label: 'Engineering Base', value: estimate.total_amount },
                  { label: 'Labour Welfare Cess', value: estimate.labour_cess },
                  { label: 'Goods & Services Tax', value: estimate.gst },
                  { label: 'Project Contingencies', value: estimate.contingency },
                  { label: 'Resource Royalty', value: estimate.royalty },
                ].map((row) => (
                  <Box key={row.label} sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography variant="body2" color="text.secondary">{row.label}</Typography>
                    <Typography variant="body2" sx={{ fontWeight: 500 }}>₹{(row.value || 0).toLocaleString()}</Typography>
                  </Box>
                ))}
                <Divider sx={{ my: 1 }} />
                <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-end' }}>
                  <Typography variant="subtitle1" sx={{ fontWeight: 800 }}>Net Valuation</Typography>
                  <Typography variant="h5" color="primary" sx={{ fontWeight: 900 }}>
                    ₹{(estimate.net_amount || 0).toLocaleString()}
                  </Typography>
                </Box>
              </Stack>
            </CardContent>
          </Paper>
        </Grid>
      </Grid>

      <Box sx={{ mb: 3, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <Typography variant="h6" sx={{ fontWeight: 800 }}>
          Bill of Quantities (BOQ) <Typography component="span" variant="caption" color="text.secondary">({estimate.boq_items?.length || 0} Registered Items)</Typography>
        </Typography>
        <Stack direction="row" spacing={1}>
           <Button size="small" startIcon={<LogisticsIcon />} variant="outlined" sx={{ borderRadius: 2 }}>Material Schedule</Button>
           <Button size="small" startIcon={<WorkflowIcon />} variant="outlined" sx={{ borderRadius: 2 }}>Audit Trail</Button>
        </Stack>
      </Box>

      <Paper variant="outlined" sx={{ borderRadius: 4, overflow: 'hidden' }}>
        <DataTable
          columns={boqColumns}
          data={estimate.boq_items || []}
          keyExtractor={(row) => row.id}
        />
      </Paper>

      <ConfirmDialog
        open={lockDialogOpen}
        title="Promote to Engineering Ledger"
        message="Locking this estimate will generate a cryptographically verifiable record in the system. The data will become immutable and serve as the baseline for the Tender process. Proceed with Ledger Promotion?"
        confirmLabel="Promote & Lock"
        confirmColor="primary"
        onConfirm={() => lockMutation.mutate()}
        onCancel={() => setLockDialogOpen(false)}
      />
    </Box>
  );
};

export default EstimateDetailPage;

```

### File: `frontend/src/pages/estimates/EstimateListPage.tsx`

```tsx
import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Box, Button, Paper, Typography, Stack, alpha } from '@mui/material';
import { 
  Add as AddIcon, 
  LockOutlined as LockIcon,
  Search as SearchIcon,
  FilterList as FilterIcon,
  DownloadOutlined as ExportIcon,
} from '@mui/icons-material';
import { useQuery } from '@tanstack/react-query';
import { estimateApi } from '../../services/estimateApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import type { ProjectEstimate } from '../../types/estimate';

const EstimateListPage: React.FC = () => {
  const navigate = useNavigate();

  const { data: estimates, isLoading } = useQuery({
    queryKey: ['estimates'],
    queryFn: () => estimateApi.getEstimates({ limit: 100 }),
  });

  const columns = [
    { 
      id: 'estimate_number', 
      label: 'Estimate ID', 
      width: 140,
      render: (row: ProjectEstimate) => (
        <Typography variant="body2" sx={{ fontWeight: 800, color: 'primary.main', fontFamily: '"Roboto Mono", monospace', fontSize: '0.75rem' }}>
          {row.estimate_number}
        </Typography>
      )
    },
    { 
      id: 'title', 
      label: 'Project Title', 
      minWidth: 250,
      render: (row: ProjectEstimate) => (
        <Box>
          <Typography variant="body2" sx={{ fontWeight: 600 }}>{row.title}</Typography>
          <Typography variant="caption" color="text.secondary">{row.department}</Typography>
        </Box>
      )
    },
    { id: 'version', label: 'Rev', width: 60, align: 'center' as const, render: (row: ProjectEstimate) => `v${row.version}` },
    {
      id: 'total_amount',
      label: 'Base Val.',
      align: 'right' as const,
      width: 130,
      render: (row: ProjectEstimate) =>
        row.total_amount ? (
          <Typography variant="body2" sx={{ fontWeight: 500 }}>
            ₹{row.total_amount.toLocaleString()}
          </Typography>
        ) : '—',
    },
    {
      id: 'net_amount',
      label: 'Net Amount',
      align: 'right' as const,
      width: 130,
      render: (row: ProjectEstimate) =>
        row.net_amount ? (
          <Typography variant="body2" sx={{ fontWeight: 700, color: 'slate.900' }}>
            ₹{row.net_amount.toLocaleString()}
          </Typography>
        ) : '—',
    },
    {
      id: 'status',
      label: 'Governance Status',
      width: 150,
      render: (row: ProjectEstimate) => (
        <Stack direction="row" spacing={1} alignItems="center">
          <StatusChip status={row.status} label={row.status_display} />
          {row.is_locked && (
            <LockIcon sx={{ fontSize: 14, color: 'success.main' }} />
          )}
        </Stack>
      ),
    },
  ];

  return (
    <Box>
      <PageHeader
        title="Project Estimates"
        subtitle="Repository of engineering estimates, BOQ datasets, and structural valuations"
        breadcrumbs={[{ label: 'Estimates' }, { label: 'Registry' }]}
        actions={
          <Stack direction="row" spacing={1.5}>
            <Button
              variant="outlined"
              size="small"
              startIcon={<ExportIcon />}
              sx={{ borderRadius: 2 }}
            >
              Export Registry
            </Button>
            <Button
              variant="contained"
              size="small"
              startIcon={<AddIcon />}
              onClick={() => navigate('/estimates/create')}
              sx={{ borderRadius: 2 }}
            >
              Create Estimate
            </Button>
          </Stack>
        }
      />

      <Paper variant="outlined" sx={{ mb: 3, p: 2, borderRadius: 3, display: 'flex', gap: 2, alignItems: 'center', backgroundColor: alpha('#f8fafc', 0.5) }}>
        <SearchIcon sx={{ color: 'text.disabled' }} fontSize="small" />
        <Typography variant="body2" color="text.secondary" sx={{ flexGrow: 1 }}>Filter by department, scheme, or estimate ID...</Typography>
        <Button size="small" startIcon={<FilterIcon />} variant="text">Advanced Filters</Button>
      </Paper>

      {isLoading ? (
        <LoadingState message="Fetching estimate registry..." />
      ) : (
        <Paper variant="outlined" sx={{ borderRadius: 4, overflow: 'hidden' }}>
          <DataTable
            columns={columns}
            data={estimates || []}
            keyExtractor={(row) => row.id}
            onRowClick={(row) => navigate(`/estimates/${row.id}`)}
          />
        </Paper>
      )}

      {!isLoading && estimates?.length === 0 && (
        <Box sx={{ p: 10, textAlign: 'center' }}>
          <Typography variant="h6" color="text.disabled" gutterBottom>No estimates found</Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mb: 3 }}>Initialize your project pipeline by creating your first estimate.</Typography>
          <Button variant="contained" onClick={() => navigate('/estimates/create')}>Create Estimate</Button>
        </Box>
      )}
    </Box>
  );
};

export default EstimateListPage;

```

### File: `frontend/src/pages/estimates/EstimateWizardPage.tsx`

```tsx
import React, { useState, useMemo } from 'react';
import {
  Box,
  Stepper,
  Step,
  StepLabel,
  Button,
  TextField,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Typography,
  Card,
  CardContent,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  IconButton,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Grid,
  Alert,
  Chip,
  Stack,
  CircularProgress,
  alpha,
  Divider,
} from '@mui/material';
import {
  Add as AddIcon,
  DeleteOutline as DeleteIcon,
  Search as SearchIcon,
  NavigateNext,
  NavigateBefore,
  CheckCircle as CheckIcon,
  CalculateOutlined as CalculateIcon,
  InfoOutlined as InfoIcon,
  HistoryOutlined as HistoryIcon,
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { estimateApi } from '../../services/estimateApi';
import { ssrApi } from '../../services/ssrApi';
import PageHeader from '../../components/common/PageHeader';
import type { SSRItem, SSRVersion } from '../../types/ssr';

interface BOQEntry {
  tempId: string;
  item_number: string;
  description: string;
  unit: string;
  rate: number;
  quantity: number;
  total_amount: number;
  is_ssr_based: boolean;
  ssr_item_id: number | null;
  ssr_item_code: string | null;
}

const STEPS = ['Project Definition', 'Policy Context', 'BOQ Engineering', 'Final Audit'];

const EstimateWizardPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [activeStep, setActiveStep] = useState(0);

  // Step 1 state
  const [projectInfo, setProjectInfo] = useState({
    title: '',
    location: 'Mumbai, Maharashtra',
    department: 'Public Works Department',
    estimate_type: 'Original',
    funding_source: 'State Budget',
    scheme: 'District Infrastructure Plan',
  });

  // Step 2 state
  const [selectedVersionId, setSelectedVersionId] = useState<number | null>(null);

  // Step 3 state
  const [boqItems, setBoqItems] = useState<BOQEntry[]>([]);
  const [searchDialogOpen, setSearchDialogOpen] = useState(false);
  const [ssrSearchQuery, setSsrSearchQuery] = useState('');
  const [ssrSearchResults, setSsrSearchResults] = useState<SSRItem[]>([]);
  const [isSearching, setIsSearching] = useState(false);

  // Fetch SSR versions
  const { data: versions } = useQuery({
    queryKey: ['ssr-versions-active'],
    queryFn: () => ssrApi.getVersions({ status: 'active', limit: 50 }),
  });

  // Create estimate mutation
  const createMutation = useMutation({
    mutationFn: async () => {
      if (!selectedVersionId) throw new Error('Select an SSR version');

      const estimate = await estimateApi.createEstimate({
        ...projectInfo,
        ssr_version: selectedVersionId,
      });

      for (const item of boqItems) {
        await estimateApi.addBOQItem(estimate.id, {
          item_number: item.item_number,
          description: item.description,
          unit: item.unit,
          rate: item.rate,
          quantity: item.quantity,
          is_ssr_based: item.is_ssr_based,
          ssr_item: item.ssr_item_id || undefined,
        });
      }

      return estimate;
    },
    onSuccess: (data) => {
      queryClient.invalidateQueries({ queryKey: ['estimates'] });
      window.location.href = `/estimates/${data.id}`;
    },
  });

  // Financial summary
  const financialSummary = useMemo(() => {
    const baseAmount = boqItems.reduce((sum, item) => sum + item.total_amount, 0);
    const labourCess = baseAmount * 0.01;
    const gst = baseAmount * 0.18;
    const contingency = baseAmount * 0.03;
    const royalty = baseAmount * 0.05;
    const netAmount = baseAmount + labourCess + gst + contingency + royalty;
    return { baseAmount, labourCess, gst, contingency, royalty, netAmount };
  }, [boqItems]);

  const handleSSRSearch = async () => {
    if (!ssrSearchQuery.trim()) return;
    setIsSearching(true);
    try {
      const results = await ssrApi.searchItems(ssrSearchQuery);
      setSsrSearchResults(results);
    } catch {
      setSsrSearchResults([]);
    } finally {
      setIsSearching(false);
    }
  };

  const addSSRItemToBOQ = (ssrItem: SSRItem) => {
    const tempId = `temp-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`;
    const newItem: BOQEntry = {
      tempId,
      item_number: ssrItem.item_code,
      description: ssrItem.description,
      unit: ssrItem.unit,
      rate: Number(ssrItem.rate || 0),
      quantity: 1,
      total_amount: Number(ssrItem.rate || 0),
      is_ssr_based: true,
      ssr_item_id: ssrItem.id,
      ssr_item_code: ssrItem.item_code,
    };
    setBoqItems((prev) => [...prev, newItem]);
    setSearchDialogOpen(false);
  };

  const addManualItem = () => {
    const tempId = `temp-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`;
    const newItem: BOQEntry = {
      tempId,
      item_number: `${boqItems.length + 1}`,
      description: '',
      unit: 'Nos',
      rate: 0,
      quantity: 0,
      total_amount: 0,
      is_ssr_based: false,
      ssr_item_id: null,
      ssr_item_code: null,
    };
    setBoqItems((prev) => [...prev, newItem]);
  };

  const updateBOQItem = (tempId: string, field: string, value: string | number) => {
    setBoqItems((prev) =>
      prev.map((item) => {
        if (item.tempId !== tempId) return item;
        const updated = { ...item, [field]: value };
        if (field === 'rate' || field === 'quantity') {
          const rate = field === 'rate' ? Number(value) : updated.rate;
          const qty = field === 'quantity' ? Number(value) : updated.quantity;
          updated.total_amount = rate * qty;
        }
        return updated;
      })
    );
  };

  const removeBOQItem = (tempId: string) => {
    setBoqItems((prev) => prev.filter((item) => item.tempId !== tempId));
  };

  const isStepValid = (step: number): boolean => {
    switch (step) {
      case 0: return !!(projectInfo.title && projectInfo.department);
      case 1: return !!selectedVersionId;
      case 2: return boqItems.length > 0;
      case 3: return true;
      default: return false;
    }
  };

  return (
    <Box>
      <PageHeader
        title="Project Estimator"
        subtitle="Professional infrastructure estimate creation wizard with automated SSR integration"
        breadcrumbs={[{ label: 'Estimates', href: '/estimates' }, { label: 'Wizard' }]}
        actions={
           <Stack direction="row" spacing={1} alignItems="center">
             <HistoryIcon color="disabled" fontSize="small" />
             <Typography variant="caption" color="text.secondary">Autosaved just now</Typography>
           </Stack>
        }
      />

      <Box sx={{ mb: 6 }}>
        <Stepper activeStep={activeStep} alternativeLabel>
          {STEPS.map((label) => (
            <Step key={label}>
              <StepLabel sx={{ '& .MuiStepLabel-label': { fontWeight: 600, fontSize: '0.8125rem' } }}>{label}</StepLabel>
            </Step>
          ))}
        </Stepper>
      </Box>

      <Grid container spacing={4}>
        <Grid item xs={12} lg={8.5}>
          <Paper variant="outlined" sx={{ p: { xs: 3, md: 5 }, borderRadius: 4, minHeight: 500 }}>
            {/* Step 0: Definition */}
            {activeStep === 0 && (
              <Box>
                <Typography variant="h6" sx={{ fontWeight: 800, mb: 3 }}>Project Definition</Typography>
                <Grid container spacing={3}>
                  <Grid item xs={12}>
                    <TextField
                      fullWidth
                      label="Estimate Title"
                      placeholder="e.g. Reconstruction of Bridge at Village N"
                      value={projectInfo.title}
                      onChange={(e) => setProjectInfo(p => ({ ...p, title: e.target.value }))}
                    />
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Work Location"
                      value={projectInfo.location}
                      onChange={(e) => setProjectInfo(p => ({ ...p, location: e.target.value }))}
                    />
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Authorized Department"
                      value={projectInfo.department}
                      onChange={(e) => setProjectInfo(p => ({ ...p, department: e.target.value }))}
                    />
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <FormControl fullWidth>
                      <InputLabel>Estimate Category</InputLabel>
                      <Select
                        value={projectInfo.estimate_type}
                        label="Estimate Category"
                        onChange={(e) => setProjectInfo(p => ({ ...p, estimate_type: e.target.value }))}
                      >
                        <MenuItem value="Original">Original Estimate</MenuItem>
                        <MenuItem value="Revised">Revised Estimate</MenuItem>
                        <MenuItem value="Supplementary">Supplementary Estimate</MenuItem>
                      </Select>
                    </FormControl>
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Funding / Scheme"
                      value={projectInfo.scheme}
                      onChange={(e) => setProjectInfo(p => ({ ...p, scheme: e.target.value }))}
                    />
                  </Grid>
                </Grid>
              </Box>
            )}

            {/* Step 1: Policy */}
            {activeStep === 1 && (
              <Box>
                <Typography variant="h6" sx={{ fontWeight: 800, mb: 3 }}>Policy Context</Typography>
                <Alert severity="info" icon={<InfoIcon />} sx={{ mb: 4, borderRadius: 3 }}>
                  Select the Schedule of Rates (SSR) version that will govern this estimate. The system will automatically apply regional factors and unit rates from the selected context.
                </Alert>
                <Grid container spacing={3}>
                  {(versions || []).map((v: SSRVersion) => (
                    <Grid item xs={12} md={6} key={v.id}>
                      <Card 
                        variant="outlined" 
                        onClick={() => setSelectedVersionId(v.id)}
                        sx={{ 
                          cursor: 'pointer',
                          borderColor: selectedVersionId === v.id ? 'primary.main' : 'divider',
                          backgroundColor: selectedVersionId === v.id ? alpha('#2563eb', 0.05) : 'white',
                          transition: 'all 0.2s',
                          position: 'relative',
                          '&:hover': { borderColor: 'primary.main', backgroundColor: alpha('#2563eb', 0.02) }
                        }}
                      >
                        <CardContent sx={{ p: 3 }}>
                          <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                            <Box>
                              <Typography variant="subtitle1" sx={{ fontWeight: 700 }}>{v.name}</Typography>
                              <Typography variant="caption" color="text.secondary">{v.version_number} • {v.schedule_type.toUpperCase()}</Typography>
                            </Box>
                            {selectedVersionId === v.id && <CheckIcon color="primary" />}
                          </Box>
                          <Divider sx={{ my: 1.5 }} />
                          <Typography variant="body2" color="text.secondary">Contains {v.total_items.toLocaleString()} registered line items.</Typography>
                        </CardContent>
                      </Card>
                    </Grid>
                  ))}
                </Grid>
              </Box>
            )}

            {/* Step 2: BOQ Engineering */}
            {activeStep === 2 && (
              <Box>
                <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
                  <Typography variant="h6" sx={{ fontWeight: 800 }}>BOQ Engineering</Typography>
                  <Stack direction="row" spacing={1.5}>
                    <Button
                      variant="contained"
                      size="small"
                      startIcon={<SearchIcon />}
                      onClick={() => setSearchDialogOpen(true)}
                      sx={{ borderRadius: 2 }}
                    >
                      Import from SSR
                    </Button>
                    <Button
                      variant="outlined"
                      size="small"
                      startIcon={<AddIcon />}
                      onClick={addManualItem}
                      sx={{ borderRadius: 2 }}
                    >
                      Manual Line
                    </Button>
                  </Stack>
                </Box>

                <TableContainer sx={{ border: '1px solid #e2e8f0', borderRadius: 3, mb: 2 }}>
                  <Table size="small">
                    <TableHead>
                      <TableRow sx={{ backgroundColor: '#f8fafc' }}>
                        <TableCell sx={{ fontWeight: 700, width: 60 }}>Code</TableCell>
                        <TableCell sx={{ fontWeight: 700 }}>Description</TableCell>
                        <TableCell sx={{ fontWeight: 700, width: 80 }}>Unit</TableCell>
                        <TableCell sx={{ fontWeight: 700, width: 100 }} align="right">Rate (₹)</TableCell>
                        <TableCell sx={{ fontWeight: 700, width: 100 }} align="right">Quantity</TableCell>
                        <TableCell sx={{ fontWeight: 700, width: 120 }} align="right">Amount (₹)</TableCell>
                        <TableCell sx={{ width: 40 }} />
                      </TableRow>
                    </TableHead>
                    <TableBody>
                      {boqItems.map((item) => (
                        <TableRow key={item.tempId} hover>
                          <TableCell>
                            <Typography variant="caption" sx={{ fontWeight: 700, color: 'primary.main' }}>{item.item_number}</Typography>
                          </TableCell>
                          <TableCell>
                             <TextField
                              fullWidth
                              variant="standard"
                              multiline
                              value={item.description}
                              onChange={(e) => updateBOQItem(item.tempId, 'description', e.target.value)}
                              InputProps={{ disableUnderline: true, style: { fontSize: '0.8125rem', lineHeight: 1.4 } }}
                            />
                          </TableCell>
                          <TableCell>
                             <TextField
                              variant="standard"
                              value={item.unit}
                              onChange={(e) => updateBOQItem(item.tempId, 'unit', e.target.value)}
                              InputProps={{ disableUnderline: true, style: { fontSize: '0.8125rem' } }}
                            />
                          </TableCell>
                          <TableCell align="right">
                             <TextField
                              type="number"
                              variant="standard"
                              value={item.rate}
                              onChange={(e) => updateBOQItem(item.tempId, 'rate', Number(e.target.value))}
                              InputProps={{ disableUnderline: true, style: { fontSize: '0.8125rem', textAlign: 'right', fontWeight: 600 } }}
                            />
                          </TableCell>
           

... TRUNCATED. Original file length: 29403 characters ...
```

### File: `frontend/src/pages/PlaceholderPage.tsx`

```tsx
import React from 'react';
import { Box, Typography, Card, CardContent } from '@mui/material';
import PageHeader from '../components/common/PageHeader';

const PlaceholderPage: React.FC<{ title: string }> = ({ title }) => (
  <Box>
    <PageHeader title={title} />
    <Card variant="outlined">
      <CardContent>
        <Typography variant="body2" color="text.secondary">
          The {title} module is currently under development. Please check back later.
        </Typography>
      </CardContent>
    </Card>
  </Box>
);

export default PlaceholderPage;

```

### File: `frontend/src/pages/ssr/SSRExplorerPage.tsx`

```tsx
import React, { useState, useMemo, useEffect, useCallback } from 'react';
import { useSearchParams, useNavigate } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { Box, Typography, Button, Stack } from '@mui/material';
import { Add as AddIcon } from '@mui/icons-material';

import { ssrApi } from '../../services/ssrApi';
import WorkspaceShell from '../../components/layout/WorkspaceShell';
import ExplorerToolbar from '../../components/ssr/ExplorerToolbar';
import ExcelWorkspace from '../../components/ssr/ExcelWorkspace';
import PDFWorkspace from '../../components/ssr/PDFWorkspace';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';
import { SSRSourceFile, SSRSheet, ExplorerRowData, SSRMarkdownPage } from '../../types/ssr';

const SSRExplorerPage: React.FC = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  
  // URL-driven state
  const rawSourceFileId = searchParams.get('sourceFile') || searchParams.get('fileId');
  const selectedFileId = rawSourceFileId ? Number(rawSourceFileId) : null;
  const selectedSheetIndex = searchParams.get('sheet') ? Number(searchParams.get('sheet')) : 0;
  const selectedPageId = searchParams.get('pageId') ? Number(searchParams.get('pageId')) : null;
  const targetPageNumber = searchParams.get('page') ? Number(searchParams.get('page')) : null;
  const viewMode = (searchParams.get('view') as 'split' | 'original' | 'markdown') || 'split';
  const density = (searchParams.get('density') as 'compact' | 'standard') || 'compact';

  const [searchQuery, setSearchQuery] = useState('');

  // Fetch Source Files
  const { data: sourceFiles = [], isLoading: filesLoading, refetch: refetchFiles } = useQuery({
    queryKey: ['ssr-source-files-explorer'],
    queryFn: () => ssrApi.getSourceFiles({ limit: 100 }),
  });

  const selectedFile = useMemo(() => 
    sourceFiles.find((f: SSRSourceFile) => f.id === selectedFileId),
    [sourceFiles, selectedFileId]
  );

  const isExcel = selectedFile?.file_type === 'excel';
  const isPdf = selectedFile?.file_type === 'pdf';

  // Excel: Fetch Sheets
  const { data: sheetData, isLoading: sheetsLoading } = useQuery({
    queryKey: ['ssr-sheets', selectedFileId],
    queryFn: () => (selectedFileId && isExcel ? ssrApi.getSheets(selectedFileId) : null),
    enabled: !!selectedFileId && isExcel,
  });

  const sheets = sheetData?.sheets || [];
  const currentSheet = sheets[selectedSheetIndex];

  // Excel: Fetch Row Data
  const { data: rowData, isLoading: rowsLoading } = useQuery({
    queryKey: ['ssr-sheet-data', currentSheet?.id],
    queryFn: () => (currentSheet ? ssrApi.getSheetData(currentSheet.id, { limit: 1000 }) : null),
    enabled: !!currentSheet && isExcel,
  });

  // PDF: Fetch Page List (Metadata)
  const { data: pdfPages = [], isLoading: pdfPagesLoading } = useQuery({
    queryKey: ['ssr-pdf-pages', selectedFileId],
    queryFn: () => (selectedFileId && isPdf ? ssrApi.getPdfPages(selectedFileId) : null),
    enabled: !!selectedFileId && isPdf,
  });

  // PDF: Fetch Single Page Data (Lazy Loading)
  const { data: singlePageResponse, isLoading: pageDataLoading } = useQuery({
    queryKey: ['ssr-page-data', selectedPageId],
    queryFn: () => (selectedPageId ? ssrApi.getPageData(selectedPageId) : null),
    enabled: !!selectedPageId && isPdf,
  });

  // UI Handlers
  const handleFileChange = (id: number) => {
    const file = sourceFiles.find(f => f.id === id);
    setSearchParams({ 
      fileId: id.toString(),
      view: viewMode,
      density
    });
  };

  const handleSheetChange = (index: number) => {
    setSearchParams(prev => {
      prev.set('sheet', index.toString());
      return prev;
    });
  };

  const handlePageSelect = (id: number) => {
    setSearchParams(prev => {
      prev.set('pageId', id.toString());
      return prev;
    });
  };

  const handleViewModeChange = (mode: 'split' | 'original' | 'markdown') => {
    setSearchParams(prev => {
      prev.set('view', mode);
      return prev;
    });
  };

  const handleDensityChange = (d: 'compact' | 'standard') => {
    setSearchParams(prev => {
      prev.set('density', d);
      return prev;
    });
  };

  // Initial selection if none
  useEffect(() => {
    if (!selectedFileId && sourceFiles.length > 0) {
      // Don't auto-select to avoid surprising user, but maybe show first?
    }
    
    if (isPdf && pdfPages && pdfPages.length > 0) {
      // If we have a target page number from URL, find its ID
      if (targetPageNumber && !selectedPageId) {
        const targetPage = pdfPages.find((p: any) => p.page_number === targetPageNumber);
        if (targetPage) {
          handlePageSelect(targetPage.id);
          return;
        }
      }

      // Default to first page if none selected
      if (!selectedPageId) {
        handlePageSelect(pdfPages[0].id);
      }
    }
  }, [sourceFiles, isPdf, pdfPages, selectedFileId, selectedPageId, targetPageNumber]);

  const navigate = useNavigate();

  const toolbar = (
    <ExplorerToolbar
      sourceFiles={sourceFiles.filter(f => f.upload_status === 'completed')}
      selectedFileId={selectedFileId}
      onFileChange={handleFileChange}
      onRefresh={refetchFiles}
      viewMode={viewMode}
      onViewModeChange={handleViewModeChange}
      density={density}
      onDensityChange={handleDensityChange}
      searchQuery={searchQuery}
      onSearchChange={setSearchQuery}
      onSearchSubmit={() => {}} // Search is handled by filtering in workspaces
      loading={filesLoading || sheetsLoading || pdfPagesLoading}
    />
  );

  return (
    <WorkspaceShell
      title="SSR Explorer"
      subtitle={
        selectedFile 
          ? `Analyzing: ${selectedFile.file_name} • ${selectedFile.metadata?.department || 'N/A'} • ${selectedFile.metadata?.version_number || 'N/A'} • ${selectedFile.metadata?.region || 'N/A'}` 
          : 'Intelligent Schedule of Rates Inspector'
      }
      toolbar={toolbar}
      actions={
        isPdf && selectedFileId && (
          <Stack direction="row" spacing={1}>
            <Button
              variant="contained"
              size="small"
              onClick={() =>
                navigate(`/ssr/file-datasets?sourceFile=${selectedFileId}`)
              }
            >
              Open File Dataset
            </Button>
            <Button
              variant="outlined"
              size="small"
              onClick={() =>
                navigate(`/ssr/extracted-tables?sourceFile=${selectedFileId}`)
              }
            >
              View Extracted Tables
            </Button>
          </Stack>
        )
      }
      fullWidth
    >
      {!selectedFileId ? (
        <Box sx={{ flexGrow: 1, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', p: 4, textAlign: 'center' }}>
          <Typography variant="h5" color="text.secondary" gutterBottom>No Source File Selected</Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mb: 3, maxWidth: 400 }}>
            Select an ingested SSR file from the toolbar above to begin your engineering analysis.
          </Typography>
          <Button variant="contained" startIcon={<AddIcon />} href="/ssr/upload">Upload New SSR</Button>
        </Box>
      ) : isExcel ? (
        <ExcelWorkspace
          sheets={sheets}
          selectedSheetIndex={selectedSheetIndex}
          onSheetChange={handleSheetChange}
          rows={rowData?.rows || []}
          density={density}
          loading={rowsLoading}
        />
      ) : isPdf ? (
        <PDFWorkspace
          pages={pdfPages || []}
          selectedPageId={selectedPageId}
          selectedPageData={singlePageResponse?.page || null}
          onPageSelect={handlePageSelect}
          viewMode={viewMode}
          initialPage={targetPageNumber || undefined}
          initialView={viewMode}
          loading={pdfPagesLoading}
          pageLoading={pageDataLoading}
        />
      ) : (
        <Box sx={{ p: 4 }}><ErrorState message="Unsupported file type or invalid source file." /></Box>
      )}
    </WorkspaceShell>
  );
};

export default SSRExplorerPage;

```

### File: `frontend/src/pages/ssr/SSRExtractedTablesPage.tsx`

```tsx
import React, { useState, useEffect } from "react";
import {
  Box,
  Paper,
  Typography,
  Select,
  MenuItem,
  TextField,
  Button,
  Chip,
  Tabs,
  Tab,
  Table,
  TableHead,
  TableBody,
  TableRow,
  TableCell,
  Stack,
  Divider,
  List,
  ListItemButton,
  ListItemText,
  ListItemIcon,
  FormControl,
  InputLabel,
  Card,
  CardContent,
  Grid,
  Tooltip,
} from "@mui/material";
import { 
  TableChart as TableIcon, 
  Article as MarkdownIcon, 
  Code as JsonIcon,
  FilterList as FilterIcon,
  OpenInNew as OpenInNewIcon,
  Assignment as PageIcon,
  Troubleshoot as ConfidenceIcon,
  Build as BuildIcon
} from "@mui/icons-material";
import { useSearchParams, useNavigate } from "react-router-dom";
import { useTheme, alpha } from "@mui/material/styles";
import { ssrApi } from "../../services/ssrApi";
import LoadingState from "../../components/common/LoadingState";
import ErrorState from "../../components/common/ErrorState";
import EmptyState from "../../components/common/EmptyState";
import WorkspaceShell from "../../components/layout/WorkspaceShell";
import { SSRSourceFile, SSRExtractedTable } from "../../types/ssr";

const SSRExtractedTablesPage: React.FC = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const navigate = useNavigate();
  const theme = useTheme();
  
  const sourceFileIdFromUrl = searchParams.get("sourceFile");
  
  const [sourceFiles, setSourceFiles] = useState<SSRSourceFile[]>([]);
  const [loadingFiles, setLoadingFiles] = useState(true);
  const [tables, setTables] = useState<SSRExtractedTable[]>([]);
  const [loadingTables, setLoadingTables] = useState(false);
  const [selectedTableId, setSelectedTableId] = useState<number | null>(null);
  const [activeTab, setActiveTab] = useState(0);
  
  // Filters
  const [pageFilter, setPageFilter] = useState("");
  const [typeFilter, setTypeFilter] = useState("");
  const [error, setError] = useState<string | null>(null);

  const selectedSourceId = sourceFileIdFromUrl ? Number(sourceFileIdFromUrl) : null;
  const isValidSourceFileId = selectedSourceId !== null && Number.isFinite(selectedSourceId) && selectedSourceId > 0;

  const isPageColumn = (header: string) => {
    const h = header.toLowerCase();
    return h === 'page' || h === 'page no' || h === 'page number';
  };

  const isContentColumn = (header: string) => {
    const h = header.toLowerCase();
    return h === 'content' || h === 'description' || h === 'classification' || h === 'particular';
  };

  const parsePageNumber = (value: any): number | null => {
    if (!value) return null;
    const str = String(value);
    // Extract first number found. Matches "7", "1 - 6", "Page 12", "40 - 43"
    const match = str.match(/\d+/);
    return match ? parseInt(match[0]) : null;
  };

  useEffect(() => {
    loadSourceFiles();
  }, []);

  useEffect(() => {
    if (isValidSourceFileId) {
      loadExtractedTables(selectedSourceId!);
    } else {
      setTables([]);
      setSelectedTableId(null);
    }
  }, [selectedSourceId]);

  const loadSourceFiles = async () => {
    try {
      setLoadingFiles(true);
      const files = await ssrApi.getSourceFiles();
      // Filter for PDF or those likely to have extractions
      const pdfFiles = files.filter(f => f.file_type === 'pdf' || f.upload_status === 'completed');
      setSourceFiles(pdfFiles);
    } catch (error) {
      console.error("Failed to load source files", error);
    } finally {
      setLoadingFiles(false);
    }
  };

  const loadExtractedTables = async (sourceId: number) => {
    if (!sourceId || isNaN(sourceId)) return;
    
    try {
      setLoadingTables(true);
      setError(null);
      const response = await ssrApi.explorer.extractedTables(sourceId);
      if (response.success) {
        const data = response.data || [];
        setTables(data);
        if (data.length > 0 && !selectedTableId) {
          setSelectedTableId(data[0].id);
        }
      } else {
        setError(response.error || "Failed to load tables");
      }
    } catch (error: any) {
      console.error("Failed to load tables", error);
      setError(
        error?.response?.data?.error || 
        error?.response?.data?.detail || 
        "Failed to load extracted tables"
      );
    } finally {
      setLoadingTables(false);
    }
  };

  const handleSourceChange = (event: any) => {
    const id = Number(event.target.value);
    if (id) {
      setSearchParams({ sourceFile: String(id) });
    } else {
      setSearchParams({});
    }
    setSelectedTableId(null);
  };

  const selectedTable = tables.find(t => t.id === selectedTableId);
  
  const filteredTables = tables.filter(t => {
    const matchesPage = pageFilter ? t.page_number.toString() === pageFilter : true;
    const matchesType = typeFilter ? t.detected_table_type === typeFilter : true;
    return matchesPage && matchesType;
  });

  const stats = {
    totalTables: tables.length,
    totalRows: tables.reduce((sum, t) => sum + t.row_count, 0),
    pagesCovered: new Set(tables.map(t => t.page_number)).size
  };

  const renderTableContent = () => {
    if (!selectedTable) return <EmptyState title="Select a table to view" />;

    if (activeTab === 0) {
      const headers = selectedTable.headers || [];
      const rows = selectedTable.rows || [];

      if (!headers.length || !rows.length) {
        return <EmptyState title="No structured rows found" />;
      }

      const pageCol = headers.find(isPageColumn);

      return (
        <Box sx={{ overflow: "auto", height: "100%" }}>
          <Table size="small" stickyHeader>
            <TableHead>
              <TableRow>
                {headers.map((header) => (
                  <TableCell key={header} sx={{ fontWeight: 700, backgroundColor: 'background.paper' }}>
                    {header}
                  </TableCell>
                ))}
                <TableCell sx={{ fontWeight: 700, backgroundColor: 'background.paper' }}>Actions</TableCell>
              </TableRow>
            </TableHead>
            <TableBody>
              {rows.map((row, rowIndex) => {
                const targetPage = pageCol ? parsePageNumber(row[pageCol]) : null;
                const isClickable = !!targetPage;

                const handleRowClick = () => {
                  if (targetPage) {
                    navigate(`/ssr/explorer?sourceFile=${selectedSourceId}&page=${targetPage}&view=split`);
                  }
                };

                return (
                  <Tooltip 
                    key={rowIndex} 
                    title={isClickable ? "Open this section in PDF Explorer" : ""}
                    placement="top-start"
                    enterDelay={500}
                  >
                    <TableRow 
                      hover 
                      onClick={handleRowClick}
                      sx={{ 
                        cursor: isClickable ? 'pointer' : 'default',
                        '&:hover': isClickable ? { backgroundColor: alpha(theme.palette.primary.main, 0.05) } : {}
                      }}
                    >
                      {headers.map((header) => {
                        const isContent = isContentColumn(header);
                        const value = row[header] ?? "";
                        return (
                          <TableCell 
                            key={header}
                            sx={{
                              color: isContent && isClickable ? 'primary.main' : 'inherit',
                              fontWeight: isContent && isClickable ? 600 : 'inherit',
                              textDecoration: isContent && isClickable ? 'underline' : 'none',
                              textDecorationStyle: 'dotted'
                            }}
                          >
                            {value}
                          </TableCell>
                        );
                      })}
                      <TableCell>
                        {targetPage && (
                          <Button 
                            size="small" 
                            variant="text" 
                            onClick={(e) => {
                              e.stopPropagation();
                              handleRowClick();
                            }}
                            sx={{ minWidth: 0, p: 0.5 }}
                          >
                            Open P.{targetPage}
                          </Button>
                        )}
                      </TableCell>
                    </TableRow>
                  </Tooltip>
                );
              })}
            </TableBody>
          </Table>
        </Box>
      );
    }

    if (activeTab === 1) {
      return (
        <Box sx={{ p: 2, backgroundColor: '#f8fafc', borderRadius: 1, height: '100%', overflow: 'auto' }}>
          <pre style={{ margin: 0, fontFamily: 'JetBrains Mono, monospace', fontSize: '12px' }}>
            {selectedTable.raw_markdown}
          </pre>
        </Box>
      );
    }

    return (
      <Box sx={{ p: 2, backgroundColor: '#1e293b', color: '#e2e8f0', borderRadius: 1, height: '100%', overflow: 'auto' }}>
        <pre style={{ margin: 0, fontFamily: 'JetBrains Mono, monospace', fontSize: '12px' }}>
          {JSON.stringify(selectedTable.rows, null, 2)}
        </pre>
      </Box>
    );
  };

  if (loadingFiles) return <LoadingState message="Loading source files..." />;

  return (
    <WorkspaceShell
      title="Extracted Markdown Tables"
      subtitle={sourceFiles.find(f => f.id === selectedSourceId)?.file_name || "Select a source file to view extraction results"}
      actions={
        <Stack direction="row" spacing={2} alignItems="center">
          <FormControl size="small" sx={{ minWidth: 200 }}>
            <InputLabel>Source File</InputLabel>
            <Select
              value={selectedSourceId || ""}
              label="Source File"
              onChange={handleSourceChange}
            >
              {sourceFiles.map(file => (
                <MenuItem key={file.id} value={file.id}>
                  {file.file_name}
                </MenuItem>
              ))}
            </Select>
          </FormControl>
          {selectedSourceId && (
            <>
              <Button
                variant="contained"
                size="small"
                startIcon={<BuildIcon />}
                onClick={() => navigate(`/ssr/file-datasets?sourceFile=${selectedSourceId}`)}
              >
                Build File Dataset
              </Button>
              <Button
                variant="outlined"
                size="small"
                startIcon={<OpenInNewIcon />}
                onClick={() => navigate(`/ssr/explorer?sourceFile=${selectedSourceId}`)}
              >
                Open in Explorer
              </Button>
            </>
          )}
        </Stack>
      }
    >
      {!isValidSourceFileId ? (
        <EmptyState 
          title="No Source File Selected" 
          description="Please select a PDF source file from the dropdown to view its extracted markdown tables."
        />
      ) : loadingTables ? (
        <LoadingState message="Fetching extracted tables..." />
      ) : error ? (
        <Box sx={{ p: 4 }}>
          <ErrorState message={error} onRetry={() => loadExtractedTables(selectedSourceId!)} />
        </Box>
      ) : tables.length === 0 ? (
        <EmptyState 
          title="No Tables Found" 
          description="No tables were automatically extracted from this document. This usually happens if the document doesn't contain standard tabular structures or the ingestion process is still running."
        />
      ) : (
        <Box sx={{ display: 'flex', height: '100%', overflow: 'hidden' }}>
          {/* Sidebar: Table List & Filters */}
          <Box sx={{ width: 320, borderRight: '1px solid', borderColor: 'divider', display: 'flex', flexDirection: 'column' }}>
            <Box sx={{ p: 2 }}>
              <Typography variant="overline" sx={{ fontWeight: 700, color: 'text.secondary' }}>
                Quick Stats
              </Typography>
              <Grid container spacing={1} sx={{ mt: 0.5, mb: 2 }}>
                <Grid item xs={4}>
                  <Card variant="outlined" sx={{ textAlign: 'center', py: 1 }}>
                    <Typography variant="h6">{stats.totalTables}</Typography>
                    <Typography variant="caption">Tables</Typography>
                  </Card>
                </Grid>
                <Grid item xs={4}>
                  <Card variant="outlined" sx={{ textAlign: 'center', py: 1 }}>
                    <Typography variant="h6">{stats.totalRows}</Typography>
                    <Typography variant="caption">Rows</Typography>
                  </Card>
                </Grid>
                <Grid item xs={4}>
                  <Card variant="outlined" sx={{ textAlign: 'center', py: 1 }}>
                    <Typography variant="h6">{stats.pagesCovered}</Typography>
                    <Typography variant="caption">Pages</Typography>
                  </Card>
                </Grid>
              </Grid>

              <Divider sx={{ my: 2 }} />

              <Stack spacing={2}>
                <TextField
                  label="Filter by Page"
                  size="small"
                  fullWidth
                  value={pageFilter}
                  onChange={(e) => setPageFilter(e.target.value)}
                  InputProps={{ startAdornment: <PageIcon sx={{ mr: 1, color: 'action.active', fontSize: 18 }} /> }}
                />
                <FormControl size="small" fullWidth>
                  <InputLabel>Table Type</InputLabel>
                  <Select
                    value={typeFilter}
                    label="Table Type"
                    onChange={(e) => setTypeFilter(e.target.value)}
                  >
                    <MenuItem value="">All Types</MenuItem>
                    <MenuItem value="ssr_items">SSR Items</MenuItem>
                    <MenuItem value="material_rates">Material Rates</MenuItem>
                    <MenuItem value="labour_rates">Labour Rates</MenuItem>
                    <MenuItem value="machinery_rates">Machinery Rates</MenuItem>
                    <MenuItem value="unknown">Unknown</MenuItem>
                  </Select>
                </FormControl>
              </Stack>
            </Box>

            <Divider />

            <List sx={{ flexGrow: 1, overflow: 'auto', p: 0 }}>
              {filteredTables.map((table) => (
                <ListItemButton
                  key={table.id}
                  selected={selectedTableId === table.id}
                  onClick={() => setSelectedTableId(table.id)}
                  sx={{
                    borderLeft: selectedTableId === table.id ? '4px solid' : '4px solid transparent',
                    borderLeftColor: 'primary.main',
                  }}
                >
                  <ListItemIcon sx={{ minWidth: 40 }}>
                    <TableIcon color={selectedTableId === table.id ? "primary" : "action"} fontSize="small" />
                  </ListItemIcon>
                  <ListItemText
                    primary={`Table ${table.table_index} (Page ${table.page_number})`}
                    secondary={
                      <Stack direction="row" spacing={1} sx={{ mt: 0.5 }}>
                        <Chip label={`${table.row_count} rows`} size="small" variant="outlined" sx={{ height: 18, fontSize: '10px' }} />
                        {table.detected_table_type && (
                          <Chip 
                            label={table.detected_table_type.replace('_', ' ')} 
                            size="small" 
                            color={table.detected_table_type === 'ssr_items' ? "success" : "default"}
                            variant="filled"
                            sx={{ height: 18, fontSize: '10px' }} 
                          />


... TRUNCATED. Original file length: 19093 characters ...
```

### File: `frontend/src/pages/ssr/SSRFileDatasetPage.tsx`

```tsx
import React, { useState, useEffect } from "react";
import {
  Box,
  Paper,
  Typography,
  Select,
  MenuItem,
  TextField,
  Button,
  Chip,
  Tabs,
  Tab,
  Table,
  TableHead,
  TableBody,
  TableRow,
  TableCell,
  Stack,
  Divider,
  List,
  ListItemButton,
  ListItemText,
  ListItemIcon,
  FormControl,
  InputLabel,
  Card,
  CardContent,
  Grid,
  Tooltip,
  TablePagination,
} from "@mui/material";
import {
  Storage as DatasetIcon,
  ViewModule as GroupIcon,
  ListAlt as RowsIcon,
  Code as JsonIcon,
  Schema as SchemaIcon,
  Build as BuildIcon,
  OpenInNew as OpenInNewIcon,
  Search as SearchIcon,
  FilterList as FilterIcon,
  CheckCircle as SuccessIcon,
  Error as ErrorIcon,
  Sync as ProcessingIcon,
} from "@mui/icons-material";
import { useSearchParams, useNavigate } from "react-router-dom";
import { useTheme, alpha } from "@mui/material/styles";
import { ssrApi } from "../../services/ssrApi";
import LoadingState from "../../components/common/LoadingState";
import ErrorState from "../../components/common/ErrorState";
import EmptyState from "../../components/common/EmptyState";
import WorkspaceShell from "../../components/layout/WorkspaceShell";
import { 
  SSRSourceFile, 
  SSRFileDataset, 
  SSRTableGroup, 
  SSRNormalizedTableRow 
} from "../../types/ssr";

const SSRFileDatasetPage: React.FC = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const navigate = useNavigate();
  const theme = useTheme();

  const sourceFileIdFromUrl = searchParams.get("sourceFile");
  const datasetIdFromUrl = searchParams.get("datasetId");

  const [sourceFiles, setSourceFiles] = useState<SSRSourceFile[]>([]);
  const [loadingFiles, setLoadingFiles] = useState(true);
  
  const [dataset, setDataset] = useState<SSRFileDataset | null>(null);
  const [loadingDataset, setLoadingDataset] = useState(false);
  
  const [groups, setGroups] = useState<SSRTableGroup[]>([]);
  const [selectedGroupId, setSelectedGroupId] = useState<number | null>(null);
  
  const [rows, setRows] = useState<SSRNormalizedTableRow[]>([]);
  const [totalRows, setTotalRows] = useState(0);
  const [loadingRows, setLoadingRows] = useState(false);
  
  const [activeTab, setActiveTab] = useState(0);
  const [searchQuery, setSearchQuery] = useState("");
  const [page, setPage] = useState(0);
  const [rowsPerPage, setRowsPerPage] = useState(50);
  
  const [isBuilding, setIsBuilding] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const selectedSourceId = sourceFileIdFromUrl ? Number(sourceFileIdFromUrl) : null;

  useEffect(() => {
    loadSourceFiles();
  }, []);

  useEffect(() => {
    if (selectedSourceId) {
      loadDatasetBySource(selectedSourceId);
    } else if (datasetIdFromUrl) {
      loadDataset(Number(datasetIdFromUrl));
    }
  }, [selectedSourceId, datasetIdFromUrl]);

  useEffect(() => {
    if (dataset) {
      loadGroups(dataset.id);
    }
  }, [dataset]);

  useEffect(() => {
    if (selectedGroupId) {
      loadRows(selectedGroupId, page, rowsPerPage, searchQuery);
    }
  }, [selectedGroupId, page, rowsPerPage, searchQuery]);

  // Status Polling for Background Builds
  useEffect(() => {
    if (!dataset || dataset.status !== 'processing') return;

    const interval = window.setInterval(() => {
      // Reload summary to check status
      if (selectedSourceId) {
        loadDatasetBySource(selectedSourceId);
      } else if (dataset.id) {
        loadDataset(dataset.id);
      }
    }, 5000);

    return () => window.clearInterval(interval);
  }, [dataset?.id, dataset?.status, selectedSourceId]);

  const loadSourceFiles = async () => {
    try {
      setLoadingFiles(true);
      const files = await ssrApi.getSourceFiles();
      setSourceFiles(files);
    } catch (err) {
      console.error("Failed to load source files", err);
    } finally {
      setLoadingFiles(false);
    }
  };

  const loadDatasetBySource = async (sourceId: number) => {
    try {
      setLoadingDataset(true);
      setError(null);
      const ds = await ssrApi.dataset.getBySourceFile(sourceId);
      setDataset(ds);
    } catch (err: any) {
      console.error("Failed to load dataset", err);
      setError(err?.response?.data?.error || "Failed to load dataset summary");
    } finally {
      setLoadingDataset(false);
    }
  };

  const loadDataset = async (id: number) => {
    try {
      setLoadingDataset(true);
      setError(null);
      const ds = await ssrApi.dataset.get(id);
      setDataset(ds);
    } catch (err: any) {
      console.error("Failed to load dataset", err);
      setError(err?.response?.data?.error || "Failed to load dataset detail");
    } finally {
      setLoadingDataset(false);
    }
  };

  const loadGroups = async (id: number) => {
    try {
      const gList = await ssrApi.dataset.getGroups(id);
      setGroups(gList);
      if (gList.length > 0 && !selectedGroupId) {
        setSelectedGroupId(gList[0].id);
      }
    } catch (err) {
      console.error("Failed to load groups", err);
    }
  };

  const loadRows = async (groupId: number, p: number, rpp: number, q: string) => {
    try {
      setLoadingRows(true);
      const response = await ssrApi.dataset.getGroupRows(groupId, {
        limit: rpp,
        offset: p * rpp,
        search: q,
      });
      setRows(response.rows);
      setTotalRows(response.count);
    } catch (err) {
      console.error("Failed to load rows", err);
    } finally {
      setLoadingRows(false);
    }
  };

  const handleBuildDataset = async () => {
    if (!selectedSourceId) return;
    try {
      setIsBuilding(true);
      setError(null);
      // Backend build is now async (returns 202 Accepted)
      const response = await ssrApi.dataset.build(selectedSourceId);
      
      // Update local state with the initial processing dataset
      if (response && response.dataset) {
        setDataset(response.dataset);
      } else if (response) {
        // Fallback for older API versions or direct returns
        setDataset(response);
      }
      
      // Start polling happens automatically due to useEffect on dataset.status
    } catch (err: any) {
      console.error("Build failed", err);
      setError(err?.response?.data?.error || "Failed to start file dataset build. Ensure tables are extracted first.");
    } finally {
      setIsBuilding(false);
    }
  };

  const handleStopBuild = async () => {
    if (!dataset) return;
    try {
      setIsBuilding(true);
      await ssrApi.dataset.stop(dataset.id);
      await loadDataset(dataset.id);
    } catch (err: any) {
      console.error("Stop build failed", err);
    } finally {
      setIsBuilding(false);
    }
  };

  const handleSourceChange = (event: any) => {
    const id = event.target.value;
    setSearchParams({ sourceFile: String(id) });
    setDataset(null);
    setGroups([]);
    setRows([]);
    setSelectedGroupId(null);
    setPage(0);
  };

  const selectedGroup = groups.find(g => g.id === selectedGroupId);

  const renderStatusChip = (status: string) => {
    switch (status) {
      case 'ready':
        return <Chip icon={<SuccessIcon />} label="Ready" color="success" size="small" />;
      case 'processing':
        return <Chip icon={<ProcessingIcon sx={{ animation: 'spin 2s linear infinite' }} />} label="Processing" color="primary" size="small" />;
      case 'failed':
        return <Chip icon={<ErrorIcon />} label="Failed" color="error" size="small" />;
      default:
        return <Chip label={status} size="small" />;
    }
  };

  const renderContent = () => {
    if (!selectedGroup) return <EmptyState title="Select a table group" />;

    if (activeTab === 0) {
      const getColumnsForGroup = (group: SSRTableGroup) => {
        return group.canonical_headers.map(key => ({
          key,
          label: key.replace(/_/g, ' ').replace(/\b\w/g, c => c.toUpperCase())
        }));
      };

      const columns = getColumnsForGroup(selectedGroup);

      return (
        <Box sx={{ display: 'flex', flexDirection: 'column', height: '100%' }}>
          <Box sx={{ p: 2, borderBottom: '1px solid', borderColor: 'divider' }}>
            <TextField
              size="small"
              placeholder="Search in this group..."
              value={searchQuery}
              onChange={(e) => {
                setSearchQuery(e.target.value);
                setPage(0);
              }}
              InputProps={{ startAdornment: <SearchIcon sx={{ mr: 1, color: 'text.secondary' }} /> }}
              fullWidth
            />
          </Box>
          <Box sx={{ flexGrow: 1, overflow: 'auto' }}>
            {loadingRows ? (
              <LoadingState message="Loading rows..." />
            ) : rows.length === 0 ? (
              <EmptyState title="No rows found" />
            ) : (
              <Table size="small" stickyHeader>
                <TableHead>
                  <TableRow>
                    {columns.map(col => (
                      <TableCell key={col.key} sx={{ fontWeight: 700, backgroundColor: 'background.paper' }}>
                        {col.label}
                      </TableCell>
                    ))}
                    <TableCell sx={{ fontWeight: 700, backgroundColor: 'background.paper' }}>Source</TableCell>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {rows.map((row) => (
                    <TableRow key={row.id} hover>
                      {columns.map(col => (
                        <TableCell key={col.key}>
                          {col.key === 'rate' ? (row.rate?.toLocaleString() || '-') : (row.row_data[col.key] || '-')}
                        </TableCell>
                      ))}
                      <TableCell>
                        <Tooltip title="View Source Page">
                          <Button
                            size="small"
                            variant="text"
                            onClick={() => navigate(`/ssr/explorer?sourceFile=${selectedSourceId}&page=${row.page_number}&view=split`)}
                            sx={{ minWidth: 0, py: 0 }}
                          >
                            P.{row.page_number}
                          </Button>
                        </Tooltip>
                      </TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            )}
          </Box>
          <TablePagination
            component="div"
            count={totalRows}
            page={page}
            onPageChange={(_, p) => setPage(p)}
            rowsPerPage={rowsPerPage}
            onRowsPerPageChange={(e) => {
              setRowsPerPage(parseInt(e.target.value, 10));
              setPage(0);
            }}
          />
        </Box>
      );
    }

    if (activeTab === 1) {
      return (
        <Box sx={{ p: 2, backgroundColor: '#1e293b', color: '#e2e8f0', height: '100%', overflow: 'auto' }}>
          <pre style={{ margin: 0, fontFamily: 'JetBrains Mono, monospace', fontSize: '12px' }}>
            {JSON.stringify(rows.map(r => r.raw_row_data), null, 2)}
          </pre>
        </Box>
      );
    }

    if (activeTab === 2) {
      return (
        <Box sx={{ p: 3 }}>
          <Typography variant="h6" gutterBottom>Canonical Schema</Typography>
          <Divider sx={{ mb: 2 }} />
          <Grid container spacing={2}>
            {selectedGroup.canonical_headers.map(h => (
              <Grid item xs={12} sm={6} md={4} key={h}>
                <Card variant="outlined">
                  <CardContent sx={{ py: 1.5, '&:last-child': { pb: 1.5 } }}>
                    <Typography variant="subtitle2" color="primary">{h}</Typography>
                    <Typography variant="caption" color="text.secondary">
                      Aliases: {Object.keys(selectedGroup.header_aliases).filter(k => selectedGroup.header_aliases[k] === h).join(', ') || 'None'}
                    </Typography>
                  </CardContent>
                </Card>
              </Grid>
            ))}
          </Grid>
        </Box>
      );
    }

    return (
      <Box sx={{ p: 3 }}>
        <Typography variant="h6" gutterBottom>Group Metadata</Typography>
        <Divider sx={{ mb: 2 }} />
        <Stack spacing={2}>
          <Box>
            <Typography variant="overline">AI Reasoning</Typography>
            <Paper variant="outlined" sx={{ p: 2, bgcolor: alpha(theme.palette.info.main, 0.05) }}>
              <Typography variant="body2">{selectedGroup.ai_reasoning || "Rule-based classification"}</Typography>
            </Paper>
          </Box>
          <Box>
            <Typography variant="overline">Confidence</Typography>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
              <Typography variant="h4">{(selectedGroup.confidence * 100).toFixed(1)}%</Typography>
              {selectedGroup.confidence > 0.8 ? <SuccessIcon color="success" /> : <ErrorIcon color="warning" />}
            </Box>
          </Box>
        </Stack>
      </Box>
    );
  };

  return (
    <WorkspaceShell
      title="SSR File Dataset Builder"
      subtitle={dataset ? dataset.name : "Transform extracted tables into structured logical datasets"}
      actions={
        <Stack direction="row" spacing={2} alignItems="center">
          <FormControl size="small" sx={{ minWidth: 200 }}>
            <InputLabel>Source File</InputLabel>
            <Select
              value={selectedSourceId || ""}
              label="Source File"
              onChange={handleSourceChange}
            >
              {sourceFiles.map(file => (
                <MenuItem key={file.id} value={file.id}>
                  {file.file_name}
                </MenuItem>
              ))}
            </Select>
          </FormControl>
          
          {selectedSourceId && (
            <Stack direction="row" spacing={1}>
              {dataset?.status === "processing" && (
                <Button
                  variant="outlined"
                  color="error"
                  size="small"
                  onClick={handleStopBuild}
                  disabled={isBuilding}
                >
                  Stop Build
                </Button>
              )}
              <Button
                variant="contained"
                size="small"
                startIcon={dataset?.status === "processing" ? <ProcessingIcon sx={{ animation: 'spin 2s linear infinite' }} /> : <BuildIcon />}
                onClick={handleBuildDataset}
                disabled={isBuilding || dataset?.status === "processing"}
                sx={{ fontWeight: 700 }}
              >
                {dataset?.status === "processing" ? "Building..." : dataset ? "Rebuild Dataset" : "Build Dataset"}
              </Button>
            </Stack>
          )}
        </Stack>
      }
    >
      {!selectedSourceId ? (
        <EmptyState
          title="Select a source file"
          description="Choose an uploaded SSR file to build or view its structured dataset."
        />
      ) : loadingDataset ? (
        <LoadingState message="Checking for existing dataset..." />
      ) : error ? (
        <Box sx={{ p: 4 }}>
          <ErrorState message={error} />
          <Box sx={{ mt: 2, textAlign: 'center' }}>
            <Button variant="contained" onClick={handleBuildDataset}>Try Build Dataset Now</Button>
          </Box>
        </Box>
      ) : !dataset ? (
        <EmptyState
          title="No Dataset Found"
          description="This file has not been processed into a structured dataset yet. Click 'Build Dataset' to start."
          actionLabel="Build Dataset"
          onAction={handleBuildDataset}
        />
      ) : dataset.status === "processing" ? (
        <Box sx={{ display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%', p: 4, textAlign: 'center' }}>
          <ProcessingIcon sx={{ fontSize: 64, color: 'primary.main', mb:

... TRUNCATED. Original file length: 22166 characters ...
```

### File: `frontend/src/pages/ssr/SSRReviewPage.tsx`

```tsx
import React, { useState, useCallback } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Button,
  Checkbox,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Stack,
  Alert,
  Chip,
  LinearProgress,
} from '@mui/material';
import { CheckCircle, Cancel } from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { ssrApi } from '../../services/ssrApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import ConfirmDialog from '../../components/common/ConfirmDialog';
import LoadingState from '../../components/common/LoadingState';
import type { SSRItemStaging, SSRVersion, PromotionResult } from '../../types/ssr';

const SSRReviewPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [selected, setSelected] = useState<Set<number>>(new Set());
  const [versionId, setVersionId] = useState<number | null>(null);
  const [confirmPromote, setConfirmPromote] = useState(false);
  const [promoteResult, setPromoteResult] = useState<PromotionResult | null>(null);

  const { data: versions } = useQuery({
    queryKey: ['ssr-versions-for-review'],
    queryFn: () => ssrApi.getVersions({ status: 'draft', limit: 50 }),
  });

  const { data: stagingItems, isLoading } = useQuery({
    queryKey: ['ssr-staging-items'],
    queryFn: () => ssrApi.getReviewQueue({ min_confidence: 0.0 }),
  });

  const reviewMutation = useMutation({
    mutationFn: ({ ids, action }: { ids: number[]; action: 'review' | 'reject' }) =>
      ssrApi.bulkReview(ids, action),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['ssr-staging-items'] });
      setSelected(new Set());
    },
  });

  const promoteMutation = useMutation({
    mutationFn: () => {
      if (!versionId) throw new Error('Select a target version');
      return ssrApi.bulkPromote(Array.from(selected), versionId);
    },
    onSuccess: (data) => {
      setPromoteResult(data as PromotionResult);
      setConfirmPromote(false);
      queryClient.invalidateQueries({ queryKey: ['ssr-staging-items'] });
      setSelected(new Set());
    },
  });

  const toggleSelect = (id: number) => {
    setSelected((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  };

  const toggleAll = useCallback(() => {
    if (!stagingItems) return;
    if (selected.size === stagingItems.length) {
      setSelected(new Set());
    } else {
      setSelected(new Set(stagingItems.map((i: SSRItemStaging) => i.id)));
    }
  }, [stagingItems, selected.size]);

  const columns = [
    {
      id: 'select',
      label: (
        <Checkbox
          size="small"
          checked={stagingItems ? selected.size === stagingItems.length && stagingItems.length > 0 : false}
          indeterminate={selected.size > 0 && selected.size < (stagingItems?.length || 0)}
          onChange={toggleAll}
        />
      ),
      width: 50,
      render: (row: SSRItemStaging) => (
        <Checkbox
          size="small"
          checked={selected.has(row.id)}
          onChange={() => toggleSelect(row.id)}
        />
      ),
    },
    { id: 'item_code', label: 'Item Code', width: 120 },
    { id: 'description', label: 'Description', minWidth: 250 },
    { id: 'unit', label: 'Unit', width: 60 },
    {
      id: 'rate',
      label: 'Rate',
      align: 'right' as const,
      width: 100,
      render: (row: SSRItemStaging) => (row.rate != null ? `₹${row.rate.toLocaleString()}` : '—'),
    },
    { id: 'category', label: 'Category', width: 120 },
    { id: 'chapter', label: 'Chapter', width: 120 },
    {
      id: 'confidence',
      label: 'Confidence',
      width: 100,
      render: (row: SSRItemStaging) => (
        <LinearProgress
          variant="determinate"
          value={row.confidence * 100}
          color={row.confidence >= 0.8 ? 'success' : row.confidence >= 0.5 ? 'warning' : 'error'}
          sx={{ height: 8, borderRadius: 4 }}
        />
      ),
    },
    {
      id: 'review_status',
      label: 'Status',
      width: 100,
      render: (row: SSRItemStaging) => <StatusChip status={row.review_status} />,
    },
  ];

  return (
    <Box>
      <PageHeader
        title="Review & Promote"
        subtitle="Review staging items and promote to SSR versions"
        breadcrumbs={[{ label: 'SSR Center' }, { label: 'Review & Promote' }]}
        actions={
          <Stack direction="row" spacing={1}>
            <Button
              variant="outlined"
              size="small"
              startIcon={<CheckCircle />}
              disabled={selected.size === 0}
              onClick={() => reviewMutation.mutate({ ids: Array.from(selected), action: 'review' })}
            >
              Mark Reviewed ({selected.size})
            </Button>
            <Button
              variant="outlined"
              size="small"
              color="error"
              startIcon={<Cancel />}
              disabled={selected.size === 0}
              onClick={() => reviewMutation.mutate({ ids: Array.from(selected), action: 'reject' })}
            >
              Reject ({selected.size})
            </Button>
            <Button
              variant="contained"
              size="small"
              disabled={selected.size === 0 || !versionId}
              onClick={() => setConfirmPromote(true)}
            >
              Promote to Version
            </Button>
          </Stack>
        }
      />

      <Card variant="outlined" sx={{ mb: 2, p: 1.5, display: 'flex', gap: 2, alignItems: 'center' }}>
        <FormControl size="small" sx={{ minWidth: 200 }}>
          <InputLabel>Target Version</InputLabel>
          <Select
            value={versionId ?? ''}
            label="Target Version"
            onChange={(e) => setVersionId(Number(e.target.value))}
          >
            {(versions || []).map((v: SSRVersion) => (
              <MenuItem key={v.id} value={v.id}>
                {v.name} ({v.version_number})
              </MenuItem>
            ))}
          </Select>
        </FormControl>

        <Typography variant="caption" color="text.secondary">
          {stagingItems?.length ?? 0} items in review queue • {selected.size} selected
        </Typography>
      </Card>

      {promoteResult && (
        <Alert
          severity="success"
          sx={{ mb: 2 }}
          onClose={() => setPromoteResult(null)}
        >
          Promotion complete. 
          <Box sx={{ mt: 1 }}>
            <Typography variant="caption">
              Promoted: {promoteResult.promoted} •{' '}
              Skipped Duplicates: {promoteResult.skipped_duplicates?.length ?? 0} •{' '}
              Conflicts: {promoteResult.conflict_items?.length ?? 0}
            </Typography>
          </Box>
        </Alert>
      )}

      {isLoading ? (
        <LoadingState />
      ) : (
        <DataTable
          columns={columns}
          data={stagingItems || []}
          keyExtractor={(row) => row.id}
        />
      )}

      <ConfirmDialog
        open={confirmPromote}
        title="Confirm Promotion"
        message={`Are you sure you want to promote ${selected.size} items to the selected version? This will make them available for estimates.`}
        confirmLabel="Promote"
        onConfirm={() => promoteMutation.mutate()}
        onCancel={() => setConfirmPromote(false)}
      />
    </Box>
  );
};

export default SSRReviewPage;

```

### File: `frontend/src/pages/ssr/SSRVersionManagerPage.tsx`

```tsx
import React, { useState } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Button,
  Chip,
  IconButton,
  Tooltip,
  Stack,
  Alert,
} from '@mui/material';
import {
  CheckCircle as ActivateIcon,
  Archive as ArchiveIcon,
  Lock as LockIcon,
  Visibility as ViewIcon,
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { ssrApi } from '../../services/ssrApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import ConfirmDialog from '../../components/common/ConfirmDialog';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';
import type { SSRVersion } from '../../types/ssr';
import { canUploadSSR } from '../../types/auth';
import { useAuthStore } from '../../stores/authStore';

const SSRVersionManagerPage: React.FC = () => {
  const queryClient = useQueryClient();
  const { user } = useAuthStore();
  const [confirmAction, setConfirmAction] = useState<{
    id: number;
    action: string;
  } | null>(null);

  const { data: versions, isLoading, isError, refetch } = useQuery({
    queryKey: ['ssr-versions'],
    queryFn: () => ssrApi.getVersions({ limit: 100 }),
  });

  const activateMutation = useMutation({
    mutationFn: (id: number) => ssrApi.activateVersion(id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['ssr-versions'] });
      setConfirmAction(null);
    },
  });

  const columns = [
    { id: 'name', label: 'Version Name' },
    { id: 'version_number', label: 'Version #' },
    { id: 'department', label: 'Department' },
    { id: 'schedule_type', label: 'Type' },
    { id: 'total_items', label: 'Items', align: 'right' as const },
    { id: 'status', label: 'Status', render: (row: SSRVersion) => <StatusChip status={row.status} /> },
    {
      id: 'is_latest',
      label: 'Latest',
      render: (row: SSRVersion) =>
        row.is_latest ? <Chip label="LATEST" size="small" color="primary" variant="outlined" /> : '',
    },
    {
      id: 'actions',
      label: 'Actions',
      render: (row: SSRVersion) => (
        <Stack direction="row" spacing={0.5}>
          {row.status === 'draft' && canUploadSSR(user?.role || 'VIEWER') && (
            <Tooltip title="Activate Version">
              <IconButton
                size="small"
                color="success"
                onClick={() => setConfirmAction({ id: row.id, action: 'activate' })}
              >
                <ActivateIcon fontSize="small" />
              </IconButton>
            </Tooltip>
          )}
          {row.status === 'active' && (
            <Tooltip title="Immutable — Cannot be modified">
              <LockIcon fontSize="small" color="action" />
            </Tooltip>
          )}
          <Tooltip title="View Details">
            <IconButton size="small" onClick={() => {}}>
              <ViewIcon fontSize="small" />
            </IconButton>
          </Tooltip>
        </Stack>
      ),
    },
  ];

  return (
    <Box>
      <PageHeader
        title="SSR Version Manager"
        subtitle="Manage SSR version lifecycle — draft, activate, archive"
        breadcrumbs={[{ label: 'SSR Center' }, { label: 'Version Manager' }]}
      />

      {isLoading && <LoadingState />}
      {isError && (
        <ErrorState
          message="Failed to load SSR versions"
          onRetry={() => refetch()}
        />
      )}

      {!isLoading && !isError && (
        <>
          {versions?.some((v: SSRVersion) => v.status === 'active') && (
            <Alert severity="info" sx={{ mb: 2 }}>
              Active SSR versions are <strong>immutable</strong>. They cannot be modified
              because they may be referenced by estimates and tenders.
            </Alert>
          )}

          <DataTable
            columns={columns}
            data={versions || []}
            keyExtractor={(row) => row.id}
          />
        </>
      )}

      <ConfirmDialog
        open={!!confirmAction}
        title={`Confirm ${confirmAction?.action}`}
        message={`Are you sure you want to ${confirmAction?.action} this SSR version? This action may affect existing estimates.`}
        confirmLabel={confirmAction?.action === 'activate' ? 'Activate' : 'Confirm'}
        confirmColor="primary"
        onConfirm={() => {
          if (confirmAction?.action === 'activate') {
            activateMutation.mutate(confirmAction.id);
          }
        }}
        onCancel={() => setConfirmAction(null)}
      />
    </Box>
  );
};

export default SSRVersionManagerPage;

```

### File: `frontend/src/pages/tenders/BidEvaluationPage.tsx`

```tsx
import React, { useState } from 'react';
import {
  Box,
  Card,
  Typography,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Button,
  Alert,
  CircularProgress,
} from '@mui/material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { tenderApi } from '../../services/tenderApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import type { Tender, Bid } from '../../types/tender';

const BidEvaluationPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [selectedTenderId, setSelectedTenderId] = useState<number | null>(null);

  const { data: tenders } = useQuery({
    queryKey: ['tenders-for-eval'],
    queryFn: () => tenderApi.getTenders({ status: 'evaluation', limit: 50 }),
  });

  const evaluateMutation = useMutation({
    mutationFn: (tenderId: number) => tenderApi.evaluateBids(tenderId),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['tenders-for-eval'] });
    },
  });

  const bidColumns = [
    { id: 'bid_number', label: 'Bid #', width: 130 },
    { id: 'contractor', label: 'Contractor', width: 200, render: (row: Bid) => row.contractor_name || row.contractor },
    {
      id: 'bid_amount',
      label: 'Bid Amount',
      align: 'right' as const,
      width: 140,
      render: (row: Bid) => `₹${(row.bid_amount || 0).toLocaleString()}`,
    },
    {
      id: 'evaluation_score',
      label: 'Score',
      align: 'right' as const,
      width: 80,
      render: (row: Bid) => row.evaluation_score?.toFixed(1) || '—',
    },
    {
      id: 'ranking',
      label: 'Rank',
      align: 'right' as const,
      width: 70,
      render: (row: Bid) =>
        row.ranking ? (row.ranking === 1 ? '🥇' : row.ranking === 2 ? '🥈' : row.ranking === 3 ? '🥉' : `#${row.ranking}`) : '—',
    },
    {
      id: 'status',
      label: 'Status',
      width: 120,
      render: (row: Bid) => <StatusChip status={row.status} />,
    },
  ];

  const selectedTender = tenders?.find((t: Tender) => t.id === selectedTenderId);

  return (
    <Box>
      <PageHeader
        title="Bid Evaluation"
        subtitle="Evaluate and compare bids for tenders under evaluation"
        breadcrumbs={[{ label: 'Tenders' }, { label: 'Bid Evaluation' }]}
        actions={
          selectedTenderId ? (
            <Button
              variant="contained"
              onClick={() => evaluateMutation.mutate(selectedTenderId)}
              disabled={evaluateMutation.isPending}
            >
              {evaluateMutation.isPending ? <CircularProgress size={20} /> : 'Run Evaluation'}
            </Button>
          ) : undefined
        }
      />

      <Card variant="outlined" sx={{ mb: 3, p: 2 }}>
        <FormControl size="small" sx={{ minWidth: 300 }}>
          <InputLabel>Select Tender for Evaluation</InputLabel>
          <Select
            value={selectedTenderId ?? ''}
            label="Select Tender for Evaluation"
            onChange={(e) => setSelectedTenderId(Number(e.target.value))}
          >
            {(tenders || []).map((t: Tender) => (
              <MenuItem key={t.id} value={t.id}>
                {t.tender_number} — {t.title}
              </MenuItem>
            ))}
          </Select>
        </FormControl>
      </Card>

      {evaluateMutation.isSuccess && (
        <Alert severity="success" sx={{ mb: 2 }}>
          Bid evaluation completed successfully. Review the results below.
        </Alert>
      )}

      {selectedTender && (
        <>
          <Typography variant="subtitle2" sx={{ mb: 1 }}>
            Bids for {selectedTender.title}
          </Typography>
          <DataTable
            columns={bidColumns}
            data={selectedTender.bids || []}
            keyExtractor={(row) => row.id}
          />
        </>
      )}

      {!selectedTenderId && (
        <Card variant="outlined" sx={{ p: 4, textAlign: 'center' }}>
          <Typography color="text.secondary">
            Select a tender to view and evaluate bids.
          </Typography>
        </Card>
      )}
    </Box>
  );
};

export default BidEvaluationPage;

```

### File: `frontend/src/pages/tenders/TenderDetailPage.tsx`

```tsx
import React from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  Stack,
  Button,
  Divider,
} from '@mui/material';
import { ArrowBack } from '@mui/icons-material';
import { useQuery } from '@tanstack/react-query';
import { tenderApi } from '../../services/tenderApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';
import type { Tender, TenderItem } from '../../types/tender';

const TenderDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();

  const { data: tender, isLoading, isError, refetch } = useQuery({
    queryKey: ['tender', id],
    queryFn: () => tenderApi.getTender(Number(id)),
    enabled: !!id,
  });

  if (isLoading) return <LoadingState />;
  if (isError || !tender) return <ErrorState onRetry={() => refetch()} />;

  const itemColumns = [
    { id: 'item_number', label: '#', width: 60 },
    { id: 'description', label: 'Description', minWidth: 250 },
    { id: 'unit', label: 'Unit', width: 60 },
    { id: 'estimated_quantity', label: 'Est. Qty', align: 'right' as const, width: 90 },
    { id: 'estimated_rate', label: 'Est. Rate', align: 'right' as const, width: 100, render: (row: TenderItem) => `₹${row.estimated_rate?.toLocaleString()}` },
    { id: 'estimated_amount', label: 'Amount', align: 'right' as const, width: 120, render: (row: TenderItem) => `₹${row.estimated_amount?.toLocaleString()}` },
  ];

  return (
    <Box>
      <PageHeader
        title={tender.title}
        subtitle={tender.tender_number}
        breadcrumbs={[
          { label: 'Tenders', href: '/tenders' },
          { label: tender.tender_number },
        ]}
        actions={
          <Button variant="outlined" startIcon={<ArrowBack />} onClick={() => navigate('/tenders')}>
            Back
          </Button>
        }
      />

      <Grid container spacing={2} sx={{ mb: 3 }}>
        <Grid item xs={12} md={8}>
          <Card variant="outlined">
            <CardContent>
              <Typography variant="subtitle2" gutterBottom>Tender Details</Typography>
              <Grid container spacing={2}>
                <Grid item xs={6}>
                  <Typography variant="caption" color="text.secondary">Department</Typography>
                  <Typography variant="body2">{tender.department}</Typography>
                </Grid>
                <Grid item xs={6}>
                  <Typography variant="caption" color="text.secondary">Location</Typography>
                  <Typography variant="body2">{tender.location || '—'}</Typography>
                </Grid>
                <Grid item xs={12}>
                  <Typography variant="caption" color="text.secondary">Work Description</Typography>
                  <Typography variant="body2">{tender.work_description || '—'}</Typography>
                </Grid>
              </Grid>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={4}>
          <Card variant="outlined">
            <CardContent>
              <Typography variant="subtitle2" gutterBottom>Financials</Typography>
              <Stack spacing={0.5}>
                <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Typography variant="body2" color="text.secondary">Estimated</Typography>
                  <Typography variant="body2">₹{(tender.estimated_amount || 0).toLocaleString()}</Typography>
                </Box>
                <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Typography variant="body2" color="text.secondary">Earnest Money</Typography>
                  <Typography variant="body2">₹{(tender.earnest_money || 0).toLocaleString()}</Typography>
                </Box>
                <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Typography variant="body2" color="text.secondary">Security Deposit</Typography>
                  <Typography variant="body2">₹{(tender.security_deposit || 0).toLocaleString()}</Typography>
                </Box>
                <Divider sx={{ my: 0.5 }} />
                <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Typography variant="body2" color="text.secondary">Status</Typography>
                  <StatusChip status={tender.status} />
                </Box>
              </Stack>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      <Typography variant="subtitle2" sx={{ mb: 1 }}>
        Tender Items ({tender.items?.length || 0})
      </Typography>
      <DataTable columns={itemColumns} data={tender.items || []} keyExtractor={(row) => row.id} />
    </Box>
  );
};

export default TenderDetailPage;

```

### File: `frontend/src/pages/tenders/TenderListPage.tsx`

```tsx
import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Box } from '@mui/material';
import { useQuery } from '@tanstack/react-query';
import { tenderApi } from '../../services/tenderApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import type { Tender } from '../../types/tender';

const TenderListPage: React.FC = () => {
  const navigate = useNavigate();

  const { data: tenders, isLoading } = useQuery({
    queryKey: ['tenders'],
    queryFn: () => tenderApi.getTenders({ limit: 100 }),
  });

  const columns = [
    { id: 'tender_number', label: 'Tender #', width: 150 },
    { id: 'title', label: 'Title', minWidth: 250 },
    { id: 'department', label: 'Department', width: 120 },
    {
      id: 'estimated_amount',
      label: 'Est. Amount',
      align: 'right' as const,
      width: 140,
      render: (row: Tender) =>
        row.estimated_amount ? `₹${row.estimated_amount.toLocaleString()}` : '—',
    },
    {
      id: 'status',
      label: 'Status',
      width: 120,
      render: (row: Tender) => <StatusChip status={row.status} />,
    },
    {
      id: 'is_ssr_based',
      label: 'SSR',
      width: 60,
      render: (row: Tender) => (row.is_ssr_based ? '✓' : '—'),
    },
  ];

  return (
    <Box>
      <PageHeader
        title="Tenders"
        subtitle="Manage tenders, bids, and work orders"
        breadcrumbs={[{ label: 'Tenders' }, { label: 'List' }]}
      />

      {isLoading ? (
        <LoadingState />
      ) : (
        <DataTable
          columns={columns}
          data={tenders || []}
          keyExtractor={(row) => row.id}
          onRowClick={(row) => navigate(`/tenders/${row.id}`)}
        />
      )}
    </Box>
  );
};

export default TenderListPage;

```

### File: `frontend/src/pages/workflow/ApprovalDashboardPage.tsx`

```tsx
import React, { useState } from 'react';
import {
  Box,
  Typography,
  Button,
  Stack,
  TextField,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Tabs,
  Tab,
} from '@mui/material';
import { CheckCircle, Cancel } from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { workflowApi } from '../../services/workflowApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import type { ApprovalInstance } from '../../types/workflow';

const ApprovalDashboardPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [statusFilter, setStatusFilter] = useState('pending');
  const [actionDialog, setActionDialog] = useState<{
    instanceId: number;
    decision: string;
  } | null>(null);
  const [remarks, setRemarks] = useState('');

  const { data: approvals, isLoading } = useQuery({
    queryKey: ['my-approvals', statusFilter],
    queryFn: () => workflowApi.getMyApprovals(statusFilter),
  });

  const processMutation = useMutation({
    mutationFn: ({
      instanceId,
      decision,
      remarks,
    }: {
      instanceId: number;
      decision: string;
      remarks: string;
    }) => workflowApi.processApproval(instanceId, decision as 'approved' | 'rejected' | 'return', remarks),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['my-approvals'] });
      setActionDialog(null);
      setRemarks('');
    },
  });

  const columns = [
    { id: 'workflow_name', label: 'Workflow', width: 180 },
    { id: 'content_type_name', label: 'Type', width: 120 },
    { id: 'object_id', label: 'Ref #', width: 80 },
    {
      id: 'current_status',
      label: 'Status',
      width: 110,
      render: (row: ApprovalInstance) => <StatusChip status={row.current_status} />,
    },
    {
      id: 'submitted_at',
      label: 'Submitted',
      width: 160,
      render: (row: ApprovalInstance) =>
        row.submitted_at ? new Date(row.submitted_at).toLocaleDateString() : '—',
    },
    { id: 'remarks', label: 'Remarks', minWidth: 200 },
    {
      id: 'actions',
      label: 'Actions',
      width: 200,
      render: (row: ApprovalInstance) =>
        row.current_status === 'pending' ? (
          <Stack direction="row" spacing={0.5}>
            <Button
              size="small"
              variant="outlined"
              color="success"
              startIcon={<CheckCircle />}
              onClick={() => setActionDialog({ instanceId: row.id, decision: 'approved' })}
            >
              Approve
            </Button>
            <Button
              size="small"
              variant="outlined"
              color="error"
              startIcon={<Cancel />}
              onClick={() => setActionDialog({ instanceId: row.id, decision: 'rejected' })}
            >
              Reject
            </Button>
          </Stack>
        ) : (
          <StatusChip status={row.current_status} />
        ),
    },
  ];

  return (
    <Box>
      <PageHeader
        title="Approval Dashboard"
        subtitle="Review and process pending approvals"
        breadcrumbs={[{ label: 'Workflow' }]}
      />

      <Tabs
        value={statusFilter}
        onChange={(_, v) => setStatusFilter(v)}
        sx={{ mb: 2, borderBottom: '1px solid', borderColor: 'divider' }}
      >
        <Tab label="Pending" value="pending" />
        <Tab label="All" value="all" />
      </Tabs>

      {isLoading ? (
        <LoadingState />
      ) : (
        <DataTable
          columns={columns}
          data={approvals || []}
          keyExtractor={(row) => row.id}
        />
      )}

      <Dialog open={!!actionDialog} onClose={() => setActionDialog(null)} maxWidth="sm" fullWidth>
        <DialogTitle>
          {actionDialog?.decision === 'approved' ? 'Approve' : actionDialog?.decision === 'rejected' ? 'Reject' : 'Return'} Request
        </DialogTitle>
        <DialogContent>
          <TextField
            fullWidth
            multiline
            rows={3}
            label="Remarks"
            value={remarks}
            onChange={(e) => setRemarks(e.target.value)}
            sx={{ mt: 1 }}
          />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setActionDialog(null)}>Cancel</Button>
          <Button
            variant="contained"
            color={actionDialog?.decision === 'approved' ? 'success' : 'error'}
            onClick={() => {
              if (actionDialog) {
                processMutation.mutate({
                  instanceId: actionDialog.instanceId,
                  decision: actionDialog.decision,
                  remarks,
                });
              }
            }}
            disabled={processMutation.isPending}
          >
            {actionDialog?.decision === 'approved' ? 'Confirm Approval' : 'Confirm Rejection'}
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default ApprovalDashboardPage;

```

### File: `frontend/src/services/apiClient.ts`

```typescript
import axios, { AxiosError, InternalAxiosRequestConfig } from 'axios';
import toast from 'react-hot-toast';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '/api/v1';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
});

let isRefreshing = false;
let failedQueue: Array<{
  resolve: (token: string) => void;
  reject: (error: unknown) => void;
}> = [];

const processQueue = (error: unknown, token: string | null = null) => {
  failedQueue.forEach((prom) => {
    if (error) {
      prom.reject(error);
    } else if (token) {
      prom.resolve(token);
    }
  });
  failedQueue = [];
};

apiClient.interceptors.request.use(
  (config: InternalAxiosRequestConfig) => {
    const token = localStorage.getItem('access_token');
    if (token && config.headers) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

apiClient.interceptors.response.use(
  (response) => response,
  async (error: AxiosError) => {
    const originalRequest = error.config as InternalAxiosRequestConfig & {
      _retry?: boolean;
    };

    if (error.response?.status === 401 && !originalRequest._retry) {
      const refreshToken = localStorage.getItem('refresh_token');

      if (!refreshToken) {
        clearAuthAndRedirect();
        return Promise.reject(error);
      }

      if (isRefreshing) {
        return new Promise((resolve, reject) => {
          failedQueue.push({ resolve, reject });
        }).then((token) => {
          if (originalRequest.headers) {
            originalRequest.headers.Authorization = `Bearer ${token}`;
          }
          return apiClient(originalRequest);
        });
      }

      originalRequest._retry = true;
      isRefreshing = true;

      try {
        const { data } = await axios.post(`${API_BASE_URL}/auth/refresh/`, {
          refresh: refreshToken,
        });

        localStorage.setItem('access_token', data.access);

        if (data.refresh) {
          localStorage.setItem('refresh_token', data.refresh);
        }

        processQueue(null, data.access);

        if (originalRequest.headers) {
          originalRequest.headers.Authorization = `Bearer ${data.access}`;
        }

        return apiClient(originalRequest);
      } catch (refreshError) {
        processQueue(refreshError, null);
        clearAuthAndRedirect();
        return Promise.reject(refreshError);
      } finally {
        isRefreshing = false;
      }
    }

    const message = extractErrorMessage(error);
    if (error.response?.status !== 401 && message) {
      toast.error(message, { duration: 4000 });
    }

    return Promise.reject(error);
  }
);

function extractErrorMessage(error: AxiosError): string {
  const data = error.response?.data as Record<string, unknown> | undefined;
  if (data?.error && typeof data.error === 'string') return data.error;
  if (data?.detail && typeof data.detail === 'string') return data.detail;
  if (error.message) return error.message;
  return 'An unexpected error occurred';
}

export function handleApiResponse<T>(data: any): T {
  if (data.results) return data.results as T;
  if (data.data !== undefined) return data.data as T;
  return data as T;
}

function clearAuthAndRedirect() {
  localStorage.removeItem('access_token');
  localStorage.removeItem('refresh_token');
  localStorage.removeItem('user');
  if (window.location.pathname !== '/login') {
    window.location.href = '/login';
  }
}

export default apiClient;

```

### File: `frontend/src/services/ssrApi.ts`

```typescript
import apiClient, { handleApiResponse } from './apiClient';
import type {
  SSRSourceFile,
  SSRVersion,
  SSRItem,
  SSRSheet,
  SSRIngestionTask,
  SSRItemStaging,
  PromotionResult,
  ExplorerRowData,
  SSRFileDataset,
  SSRTableGroup,
  SSRNormalizedTableRow,
} from '../types/ssr';
import type { PaginationParams } from '../types/api';

export const ssrApi = {
  // Source files
  uploadSourceFile: async (
    formData: FormData,
    onUploadProgress?: (progressEvent: any) => void
  ): Promise<SSRSourceFile> => {
    const { data } = await apiClient.post<any>(
      '/ssr/source-files/',
      formData,
      {
        headers: {},
        timeout: 120000,
        onUploadProgress,
      }
    );
    return handleApiResponse<SSRSourceFile>(data);
  },

  getSourceFiles: async (
    params?: PaginationParams
  ): Promise<SSRSourceFile[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/source-files/',
      { params }
    );
    return handleApiResponse<SSRSourceFile[]>(data) || [];
  },

  processSourceFile: async (
    sourceFileId: number
  ): Promise<{ task_id: number }> => {
    const { data } = await apiClient.post<any>(
      `/ssr/source-files/${sourceFileId}/process/`
    );
    return handleApiResponse<{ task_id: number }>(data);
  },
  purgeData: async (confirmPhrase: string): Promise<{ deleted_count: number }> => {
    const { data } = await apiClient.post<any>(
      '/ssr/source-files/purge/',
      { confirm_phrase: confirmPhrase }
    );
    return handleApiResponse<{ deleted_count: number }>(data);
  },

  getSheets: async (
    sourceFileId: number
  ): Promise<{ source_file: SSRSourceFile; sheets: SSRSheet[] }> => {
    const { data } = await apiClient.get<any>(
      `/ssr/explorer/source-files/${sourceFileId}/sheets/`
    );
    return handleApiResponse<{ source_file: SSRSourceFile; sheets: SSRSheet[] }>(data);
  },

  getSheetData: async (
    sheetId: number,
    params?: { limit?: number; offset?: number }
  ): Promise<{ rows: ExplorerRowData[]; count: number }> => {
    const { data } = await apiClient.get<any>(
      `/ssr/explorer/sheets/${sheetId}/data/`,
      { params }
    );
    const results = handleApiResponse<ExplorerRowData[]>(data);
    return { 
      rows: Array.isArray(results) ? results : [], 
      count: data.count ?? (Array.isArray(results) ? results.length : 0) 
    };
  },

  // Versions
  getVersions: async (
    params?: PaginationParams & { status?: string; schedule_type?: string }
  ): Promise<SSRVersion[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/versions/',
      { params }
    );
    return handleApiResponse<SSRVersion[]>(data) || [];
  },

  getVersion: async (id: number): Promise<SSRVersion> => {
    const { data } = await apiClient.get<any>(
      `/ssr/versions/${id}/`
    );
    return handleApiResponse<SSRVersion>(data);
  },

  activateVersion: async (id: number): Promise<void> => {
    await apiClient.post(`/ssr/versions/${id}/activate/`);
  },

  createRevision: async (
    id: number,
    revisionData: { name?: string; version_number?: string; version_code?: string }
  ): Promise<SSRVersion> => {
    const { data } = await apiClient.post<any>(
      `/ssr/versions/${id}/create-revision/`,
      revisionData
    );
    return handleApiResponse<SSRVersion>(data);
  },

  // Items
  getItems: async (
    params?: PaginationParams & {
      version?: number;
      category?: string;
      chapter?: string;
    }
  ): Promise<SSRItem[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/items/',
      { params }
    );
    return handleApiResponse<SSRItem[]>(data) || [];
  },

  searchItems: async (query: string): Promise<SSRItem[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/explorer/search/',
      { params: { q: query } }
    );
    const results = handleApiResponse<any>(data);
    return Array.isArray(results) ? results : results.items || [];
  },

  // Staging / Review
  getStagingItems: async (
    params?: PaginationParams & {
      task_id?: number;
      review_status?: string;
      min_confidence?: number;
    }
  ): Promise<SSRItemStaging[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/staging-items/',
      { params }
    );
    return handleApiResponse<SSRItemStaging[]>(data) || [];
  },

  getReviewQueue: async (
    params?: PaginationParams & { task_id?: number; min_confidence?: number }
  ): Promise<SSRItemStaging[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/staging-items/review_queue/',
      { params }
    );
    return handleApiResponse<SSRItemStaging[]>(data) || [];
  },

  bulkReview: async (
    stagingIds: number[],
    action: 'review' | 'reject'
  ): Promise<{ updated_count: number; new_status: string }> => {
    const { data } = await apiClient.post<any>(
      '/ssr/staging-items/bulk_review/',
      { staging_ids: stagingIds, action }
    );
    return handleApiResponse<{ updated_count: number; new_status: string }>(data);
  },

  bulkPromote: async (
    stagingIds: number[],
    versionId: number
  ): Promise<PromotionResult> => {
    const { data } = await apiClient.post<any>(
      '/ssr/staging-items/bulk_promote/',
      { staging_ids: stagingIds, version_id: versionId }
    );
    return handleApiResponse<PromotionResult>(data);
  },

  aiReconstruct: async (taskId: number): Promise<void> => {
    await apiClient.post('/ssr/staging-items/ai_reconstruct/', {
      task_id: taskId,
    });
  },

  // Ingestion tasks
  getIngestionTasks: async (
    params?: PaginationParams
  ): Promise<SSRIngestionTask[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/ingestion-tasks/',
      { params }
    );
    return handleApiResponse<SSRIngestionTask[]>(data) || [];
  },

  getIngestionTask: async (id: number): Promise<SSRIngestionTask> => {
    const { data } = await apiClient.get<any>(
      `/ssr/ingestion-tasks/${id}/`
    );
    return handleApiResponse<SSRIngestionTask>(data);
  },

  getPdfPages: async (sourceFileId: number): Promise<any[]> => {
    const { data } = await apiClient.get<any>(
      `/ssr/explorer/source-files/${sourceFileId}/pdf-pages/`
    );
    return handleApiResponse<any[]>(data) || [];
  },

  getPageData: async (pageId: number): Promise<{ 
    page: any; 
    tables: any[]; 
    layout_tables: any[];
    extracted_tables: any[];
  }> => {
    const { data } = await apiClient.get<any>(
      `/ssr/explorer/pages/${pageId}/data/`
    );
    return handleApiResponse<{ 
      page: any; 
      tables: any[]; 
      layout_tables: any[];
      extracted_tables: any[];
    }>(data);
  },

  explorer: {
    extractedTables: async (
      sourceFileId: number,
      params?: { page?: number; type?: string }
    ) => {
      const { data } = await apiClient.get<any>(
        `/ssr/explorer/source-files/${sourceFileId}/extracted-tables/`,
        { params }
      );
      return data; // Return raw response because it has 'success', 'data', 'source_file'
    },

    extractedTableDetail: async (tableId: number) => {
      const { data } = await apiClient.get<any>(
        `/ssr/explorer/extracted-tables/${tableId}/`
      );
      return data;
    },
  },

  dataset: {
    list: async (params?: PaginationParams) => {
      const { data } = await apiClient.get<any>('/ssr/file-datasets/', { params });
      return handleApiResponse<SSRFileDataset[]>(data) || [];
    },
    get: async (id: number) => {
      const { data } = await apiClient.get<any>(`/ssr/file-datasets/${id}/`);
      return handleApiResponse<SSRFileDataset>(data);
    },
    getBySourceFile: async (sourceFileId: number) => {
      const { data } = await apiClient.get<any>(`/ssr/file-datasets/source-files/${sourceFileId}/summary/`);
      return handleApiResponse<SSRFileDataset | null>(data);
    },
    build: async (sourceFileId: number) => {
      const { data } = await apiClient.post<any>(
        `/ssr/file-datasets/source-files/${sourceFileId}/build/`, 
        {},
        { timeout: 180000 } // Long timeout for build initialization
      );
      return handleApiResponse<any>(data);
    },
    stop: async (datasetId: number) => {
      const { data } = await apiClient.post<any>(`/ssr/file-datasets/${datasetId}/stop/`);
      return handleApiResponse<any>(data);
    },
    getGroups: async (id: number) => {
      const { data } = await apiClient.get<any>(`/ssr/file-datasets/${id}/groups/`);
      return handleApiResponse<SSRTableGroup[]>(data) || [];
    },
    getGroupRows: async (groupId: number, params?: PaginationParams & { search?: string; page_number?: number; item_no?: string }) => {
      const { data } = await apiClient.get<any>(`/ssr/file-datasets/groups/${groupId}/rows/`, { params });
      return {
        rows: handleApiResponse<SSRNormalizedTableRow[]>(data) || [],
        count: data.count || 0
      };
    }
  },
};

```

### File: `frontend/src/types/auth.ts`

```typescript
export interface LoginRequest {
  username: string;
  password: string;
}

export interface TokenResponse {
  access: string;
  refresh: string;
}

export interface User {
  id: number;
  username: string;
  email: string;
  role: UserRole;
  department: string;
  phone: string;
  tenant: TenantInfo;
  is_staff: boolean;
  is_superuser: boolean;
}

export type UserRole =
  | 'ADMIN'
  | 'CE'
  | 'SE'
  | 'EE'
  | 'AE'
  | 'JE'
  | 'CONTRACTOR'
  | 'VIEWER';

export interface TenantInfo {
  id: number;
  name: string;
  schema_name: string;
  tier: string;
  is_active: boolean;
}

export const ROLE_LABELS: Record<UserRole, string> = {
  ADMIN: 'Administrator',
  CE: 'Chief Engineer',
  SE: 'Superintending Engineer',
  EE: 'Executive Engineer',
  AE: 'Assistant Engineer',
  JE: 'Junior Engineer',
  CONTRACTOR: 'Contractor',
  VIEWER: 'Viewer',
};

export function canApprove(role: UserRole): boolean {
  return ['ADMIN', 'CE', 'SE', 'EE'].includes(role);
}

export function canCreateEstimate(role: UserRole): boolean {
  return ['ADMIN', 'CE', 'SE', 'EE', 'AE'].includes(role);
}

export function canLockEstimate(role: UserRole): boolean {
  return ['ADMIN', 'CE', 'SE'].includes(role);
}

export function canUploadSSR(role: UserRole): boolean {
  return ['ADMIN', 'CE', 'SE'].includes(role);
}

```

### File: `frontend/src/types/ssr.ts`

```typescript
export interface SSRSourceFile {
  id: number;
  tenant: number;
  file_name: string;
  file_type: 'excel' | 'pdf';
  file_size: number;
  file_checksum: string;
  total_pages: number | null;
  has_ocr: boolean;
  ocr_confidence: number | null;
  upload_status: SSRUploadStatus;
  uploaded_by: number | null;
  uploaded_at: string;
  processed_at: string | null;
  metadata: Record<string, unknown>;
}

export type SSRUploadStatus = 'pending' | 'processing' | 'completed' | 'failed';

export interface SSRVersion {
  id: number;
  uuid: string;
  name: string;
  version_number: string;
  version_code: string;
  effective_from: string | null;
  effective_to: string | null;
  department: string;
  region: string;
  schedule_type: SSRScheduleType;
  status: SSRVersionStatus;
  is_latest: boolean;
  is_default: boolean;
  government_order_no: string;
  order_date: string | null;
  total_items: number;
  checksum: string;
  schema_version: string;
  uploaded_by: number | null;
  uploaded_by_name: string | null;
  approved_by: number | null;
  approved_by_name: string | null;
  created_at: string;
  updated_at: string;
  activated_at: string | null;
  archived_at: string | null;
}

export type SSRScheduleType =
  | 'ssr'
  | 'csr'
  | 'mjp'
  | 'departmental'
  | 'custom';

export type SSRVersionStatus =
  | 'draft'
  | 'under_review'
  | 'active'
  | 'archived'
  | 'superseded'
  | 'rejected';

export interface SSRItem {
  id: number;
  uuid: string;
  item_code: string;
  description: string;
  unit: string;
  rate: number | null;
  labour_rate: number | null;
  material_rate: number | null;
  machinery_rate: number | null;
  category: string;
  chapter: string;
  subchapter: string;
  metadata_json: Record<string, unknown>;
  is_validated: boolean;
  validation_errors: string[];
  created_at: string;
  updated_at: string;
}

export interface SSRSheet {
  id: number;
  sheet_name: string;
  sheet_index: number;
  max_row: number | null;
  max_column: number | null;
  has_merged_cells: boolean;
  title_rows: number[];
  header_rows: number[];
  data_rows: number[];
  footer_rows: number[];
  merged_cells: MergedCellRange[];
  metadata: Record<string, unknown>;
  created_at: string;
}

export interface MergedCellRange {
  range: string;
  min_row: number;
  max_row: number;
  min_col: number;
  max_col: number;
  value: string;
}

export interface LogEntry {
  timestamp: string;
  level: 'INFO' | 'WARNING' | 'ERROR' | 'SUCCESS';
  message: string;
}

export interface SSRIngestionTask {
  id: number;
  task_type: 'excel' | 'pdf' | 'promotion';
  status: 'pending' | 'processing' | 'completed' | 'failed';
  file_name: string;
  total_items: number;
  processed_items: number;
  valid_items: number;
  invalid_items: number;
  options: Record<string, unknown>;
  error_log: unknown[];
  logs: LogEntry[];
  result_summary: Record<string, unknown>;
  started_at: string | null;
  completed_at: string | null;
  created_at: string;
}

export interface SSRItemStaging {
  id: number;
  item_code: string;
  description: string;
  unit: string;
  rate: number | null;
  labour_rate: number | null;
  material_rate: number | null;
  machinery_rate: number | null;
  category: string;
  chapter: string;
  subchapter: string;
  raw_row_data: Record<string, unknown>;
  normalized_data: Record<string, unknown>;
  metadata_json: Record<string, unknown>;
  confidence: number;
  review_status: 'pending' | 'reviewed' | 'rejected' | 'promoted';
  validation_errors: string[];
  ai_corrections: Record<string, unknown>;
  source_file_name: string | null;
  sheet_name: string | null;
  page_number: number | null;
  created_at: string;
  updated_at: string;
}

export interface SSRUploadRequest {
  file: File;
  schedule_type: SSRScheduleType;
  department: string;
  region: string;
  version_number: string;
  effective_from: string;
  name: string;
}

export interface PromotionResult {
  promoted: number;
  skipped_duplicates: Array<{ item_code: string; staging_id: number; reason: string }>;
  conflict_items: Array<{ item_code: string; reason: string }>;
  validation_errors: Array<{ item_code: string; errors: unknown }>;
  errors: string[];
}

export interface ExplorerCellData {
  col: number;
  value: string | number | null;
  type: string;
  merged: boolean;
}

export interface ExplorerRowData {
  row_index: number;
  row_type: 'title' | 'header' | 'subheader' | 'data' | 'footer' | 'empty' | 'other';
  cells: ExplorerCellData[];
}

export interface ExplorerSheetData {
  sheet_name: string;
  sheet_index: number;
  total_rows: number;
  headers: Array<{ index: number; name: string; inferred_type: string }>;
  header_row_indices: number[];
  data_start_row: number;
  merged_cells: MergedCellRange[];
  row_types: Record<string, string>;
  rows: ExplorerRowData[];
}

export interface SSRMarkdownPage {
  id: number;
  page_number: number;
  markdown_content: string;
  text_content: string;
  layout_data: Record<string, unknown>;
  table_data: any[];
  page_image: string | null;
  ocr_confidence: number | null;
  has_table: boolean;
  is_continuation: boolean;
  created_at: string;
  updated_at: string;
}

export interface SSRTableBlock {
  id: number;
  table_index: number;
  start_row: number;
  end_row: number;
  start_col: number;
  end_col: number;
  headers: any[];
  column_definitions: any[];
  data_rows: any[];
  confidence: number;
  metadata: Record<string, unknown>;
  created_at: string;
}

export interface SSRExtractedTable {
  id: number;
  table_index: number;
  page_number: number;
  markdown_page?: number;
  title?: string;
  headers: string[];
  rows: Record<string, string | number | null>[];
  raw_markdown: string;
  row_count: number;
  column_count: number;
  confidence: number;
  detected_table_type?: string;
  metadata?: Record<string, unknown>;
  created_at: string;
}

export interface SSRFileDataset {
  id: number;
  source_file: number;
  source_file_name: string;
  name: string;
  description: string;
  status: 'draft' | 'processing' | 'ready' | 'failed' | 'archived';
  status_display: string;
  total_tables: number;
  total_groups: number;
  total_rows: number;
  schema_catalog: Record<string, {
    name: string;
    headers: string[];
    row_count: number;
  }>;
  ai_summary: Record<string, any>;
  metadata: Record<string, any>;
  created_by: number | null;
  created_at: string;
  updated_at: string;
}

export interface SSRTableGroup {
  id: number;
  dataset: number;
  group_key: string;
  display_name: string;
  detected_table_type: string;
  canonical_headers: string[];
  header_aliases: Record<string, string>;
  table_count: number;
  row_count: number;
  confidence: number;
  ai_reasoning: string;
  metadata: Record<string, any>;
  created_at: string;
}

export interface SSRNormalizedTableRow {
  id: number;
  dataset: number;
  table_group: number;
  page_number: number;
  table_index: number;
  row_index: number;
  row_data: Record<string, any>;
  raw_row_data: Record<string, any>;
  item_no: string;
  description: string;
  unit: string;
  rate: number | null;
  confidence: number;
  validation_errors: string[];
  created_at: string;
}

```

### File: `generate_index.py`

```python
from pathlib import Path

ROOT = Path(".")
OUTPUT = ROOT / "FULLCODEINDEX.md"

EXCLUDE_DIRS = {
    ".git",
    "node_modules",
    "venv",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    "dist",
    "build",
    ".next",
    "coverage",
    "staticfiles",
    "media",
    "logs",
    "code_index",
}

EXCLUDE_FILES = {
    "FULLCODEINDEX.md",
    "FULLCODEINDEX.large.backup.md",
    "package-lock.json",
    "yarn.lock",
    "pnpm-lock.yaml",
    "db.sqlite3",
}

ALLOWED_EXTENSIONS = {
    ".py",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".json",
    ".md",
    ".yml",
    ".yaml",
    ".txt",
    ".env",
    ".example",
    ".css",
    ".html",
}

MAX_FILE_CHARS = 12000


def should_skip(path: Path) -> bool:
    parts = set(path.parts)

    if parts & EXCLUDE_DIRS:
        return True

    if path.name in EXCLUDE_FILES:
        return True

    if path.suffix not in ALLOWED_EXTENSIONS and path.name not in {".env", ".env.example"}:
        return True

    return False


def language_for(path: Path) -> str:
    mapping = {
        ".py": "python",
        ".js": "javascript",
        ".jsx": "jsx",
        ".ts": "typescript",
        ".tsx": "tsx",
        ".json": "json",
        ".md": "markdown",
        ".yml": "yaml",
        ".yaml": "yaml",
        ".css": "css",
        ".html": "html",
        ".txt": "text",
    }
    return mapping.get(path.suffix, "text")


def safe_read(path: Path) -> str:
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except Exception as exc:
        return f"[Could not read file: {exc}]"

    if len(text) > MAX_FILE_CHARS:
        return (
            text[:MAX_FILE_CHARS]
            + f"\n\n... TRUNCATED. Original file length: {len(text)} characters ..."
        )

    return text


def build_tree() -> str:
    lines = ["## Project Structure", ""]

    for path in sorted(ROOT.rglob("*")):
        if path == OUTPUT:
            continue

        if should_skip(path):
            continue

        depth = len(path.relative_to(ROOT).parts) - 1
        indent = "  " * depth
        marker = "📁" if path.is_dir() else "📄"
        lines.append(f"{indent}- {marker} {path.name}")

    return "\n".join(lines)


def build_source_index() -> str:
    lines = ["", "## Source Code", ""]

    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue

        if should_skip(path):
            continue

        rel = path.relative_to(ROOT)
        lang = language_for(path)
        content = safe_read(path)

        lines.append(f"### File: `{rel}`")
        lines.append("")
        lines.append(f"```{lang}")
        lines.append(content)
        lines.append("```")
        lines.append("")

    return "\n".join(lines)


def main():
    content = [
        "# InfraLedger Elite A2C - Safe Code Index",
        "",
        "> Generated safely with file exclusions and truncation.",
        "",
        build_tree(),
        build_source_index(),
    ]

    OUTPUT.write_text("\n".join(content), encoding="utf-8")
    print(f"Generated {OUTPUT}")
    print(f"Size: {OUTPUT.stat().st_size / 1024 / 1024:.2f} MB")


if __name__ == "__main__":
    main()

```

### File: `README.md`

```markdown
# InfraLedger Elite - Government Engineering ERP

InfraLedger Elite is a production-grade, multi-tenant Engineering ERP
designed for government infrastructure projects. It automates the entire
lifecycle from Schedule of Rates (SSR) ingestion to Project Closure and
DLP management, powered by Google Gemini AI and DuckDB analytics.

## 🚀 Quick Start (Dockerized Production)

### Prerequisites
- Docker & Docker Compose installed.
- A **Google Gemini API Key** (for AI-powered estimation and CAD parsing).

### Setup & Run
1. **Clone the repository.**
2. **Set your API Key**:
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   export SECRET_KEY="your-production-secret-key-here"
   ```
3. **Launch the cluster**:
   ```bash
   docker-compose up --build
   ```
4. **Access the application**:
   - **Frontend**: `http://localhost:3005`
   - **Backend API**: `http://localhost:8005/api/v1/core/health/`

---

## 🛠️ Local Development Setup

### 1. Backend (Django + PostgreSQL)
**Requirements**: Python 3.11+, PostgreSQL 15+.

1. Navigate to the backend directory: `cd backend`
2. Create virtual environment & install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. **Environment Variables** (create a `.env` file):
   ```
   SECRET_KEY=your-local-dev-secret-key
   DATABASE_URL=postgres://postgres:password@localhost:5432/infraredger
   CELERY_BROKER_URL=redis://localhost:6379/0
   GEMINI_API_KEY=your_gemini_key
   DEBUG=True
   ```
4. **Migrations** (standard Django — NOT `migrate_schemas`):
   ```bash
   python manage.py migrate
   ```
5. **Create superuser**:
   ```bash
   python manage.py createsuperuser
   ```
6. **Load initial data**:
   ```bash
   python manage.py load_initial_data
   ```
7. **Run Server**:
   ```bash
   python manage.py runserver
   ```

### 2. Frontend (React + Vite)
**Requirements**: Node.js 18+.

1. Navigate to the frontend directory: `cd frontend`
2. Install dependencies:
   ```bash
   npm install
   ```
3. **Run Dev Server**:
   ```bash
   npm run dev
   ```
4. **Access**: `http://localhost:5173`

### 3. Background Workers (Celery)
Required for AI processing and DuckDB analytics syncing.

1. Ensure Redis is running: `docker run -d -p 6379:6379 redis:7-alpine`
2. Start Worker (ingestion queue):
   ```bash
   celery -A config worker -Q ingestion -l info --concurrency=2
   ```
3. Start Worker (default queue):
   ```bash
   celery -A config worker -Q default,celery -l info --concurrency=4
   ```

---

## 🏗️ Architecture

### Multi-Tenancy (FK-Based Isolation)
Tenancy is implemented via a `tenant` ForeignKey on every model pointing
to `core.Client`. A `TenantMiddleware` resolves the current tenant from
subdomain or authenticated user. All ViewSets use `TenantScopedViewSetMixin`
to enforce automatic filtering. No `django-tenants` dependency.

### Intelligence Layer (Gemini AI)
- **AutoCAD DXF Parsing**: Extracts structured BOQ items from CAD text.
- **SSR Mapping**: Automatically maps messy Excel imports to the standard schema.
- **Smart Assistant**: "Plain English" search interface for engineers.

### Performance Layer (DuckDB OLAP)
Financial rollups and rate trends use a local DuckDB engine, synchronized
via Celery tasks to avoid blocking PostgreSQL.

### Cost Control
- Per-tenant daily AI cost limits (USD) to prevent credit burn.
- Rate drift detection: automatic flagging of anomalous rate changes (>20%).

---

## 📜 License
Internal Use Only - Proprietary Government Infrastructure Software.

```

### File: `result.json`

```json
{"result": "Comprehensive 12-bug patch cycle complete. Applied atomic AI cost guards, role-based security management, overbilling prevention, and fixed stale test configurations across the backend and test suite.", "full_index_code.md": "# InfraLedger Elite A2C - Full Code Index\nGenerated on: Mon May 04 04:15:31 UTC 2026\n\n## Project Structure\n```\nREADME.md\nbackend/apps/__init__.py\nbackend/apps/ai_agent/__init__.py\nbackend/apps/ai_agent/admin.py\nbackend/apps/ai_agent/api/urls.py\nbackend/apps/ai_agent/api/views.py\nbackend/apps/ai_agent/apps.py\nbackend/apps/ai_agent/migrations/0001_initial.py\nbackend/apps/ai_agent/migrations/0002_initial.py\nbackend/apps/ai_agent/migrations/__init__.py\nbackend/apps/ai_agent/models.py\nbackend/apps/ai_agent/serializers.py\nbackend/apps/ai_agent/services/ai_service.py\nbackend/apps/ai_agent/services/impact_analysis.py\nbackend/apps/ai_agent/tests.py\nbackend/apps/ai_agent/views.py\nbackend/apps/analytics/__init__.py\nbackend/apps/analytics/api/__init__.py\nbackend/apps/analytics/api/urls.py\nbackend/apps/analytics/api/views.py\nbackend/apps/analytics/apps.py\nbackend/apps/analytics/duckdb_engine.py\nbackend/apps/analytics/tasks.py\nbackend/apps/analytics/urls.py\nbackend/apps/billing/__init__.py\nbackend/apps/billing/api/urls.py\nbackend/apps/billing/api/views.py\nbackend/apps/billing/apps.py\nbackend/apps/billing/managers.py\nbackend/apps/billing/migrations/0001_initial.py\nbackend/apps/billing/migrations/0002_initial.py\nbackend/apps/billing/migrations/__init__.py\nbackend/apps/billing/models.py\nbackend/apps/billing/serializers.py\nbackend/apps/billing/services/__init__.py\nbackend/apps/billing/services/billing_service.py\nbackend/apps/billing/tests/test_billing_engine.py\nbackend/apps/billing/tests/test_services.py\nbackend/apps/closure/apps.py\nbackend/apps/closure/migrations/0001_initial.py\nbackend/apps/closure/migrations/0002_initial.py\nbackend/apps/closure/migrations/0003_initial.py\nbackend/apps/closure/migrations/__init__.py\nbackend/apps/closure/models.py\nbackend/apps/core/ai_resilience.py\nbackend/apps/core/api/mixins.py\nbackend/apps/core/api/permissions.py\nbackend/apps/core/api/responses.py\nbackend/apps/core/api/urls.py\nbackend/apps/core/api/views.py\nbackend/apps/core/exceptions.py\nbackend/apps/core/management/commands/finalize_versioning.py\nbackend/apps/core/management/commands/load_initial_data.py\nbackend/apps/core/migrations/0001_initial.py\nbackend/apps/core/migrations/__init__.py\nbackend/apps/core/models.py\nbackend/apps/core/security.py\nbackend/apps/core/state_machine.py\nbackend/apps/documents/__init__.py\nbackend/apps/documents/ai_services.py\nbackend/apps/documents/api.py\nbackend/apps/documents/apps.py\nbackend/apps/documents/migrations/0001_initial.py\nbackend/apps/documents/migrations/0002_initial.py\nbackend/apps/documents/migrations/__init__.py\nbackend/apps/documents/models.py\nbackend/apps/documents/tasks.py\nbackend/apps/documents/urls.py\nbackend/apps/estimator/__init__.py\nbackend/apps/estimator/api/urls.py\nbackend/apps/estimator/api/views.py\nbackend/apps/estimator/apps.py\nbackend/apps/estimator/migrations/0001_initial.py\nbackend/apps/estimator/migrations/0002_initial.py\nbackend/apps/estimator/migrations/0003_initial.py\nbackend/apps/estimator/migrations/__init__.py\nbackend/apps/estimator/models.py\nbackend/apps/estimator/serializers.py\nbackend/apps/estimator/services/estimate_service.py\nbackend/apps/estimator/tests/test_models.py\nbackend/apps/estimator/tests/test_views.py\nbackend/apps/integration/api/views.py\nbackend/apps/integration/migrations/0001_initial.py\nbackend/apps/integration/migrations/0002_initial.py\nbackend/apps/integration/migrations/__init__.py\nbackend/apps/integration/models.py\nbackend/apps/projects/apps.py\nbackend/apps/projects/migrations/0001_initial.py\nbackend/apps/projects/migrations/__init__.py\nbackend/apps/projects/models.py\nbackend/apps/ssr/__init__.py\nbackend/apps/ssr/api/__init__.py\nbackend/apps/ssr/api/explorer_views.py\nbackend/apps/ssr/api/urls.py\nbackend/apps/ssr/api/version_views.py\nbackend/apps/ssr/api/views.py\nbackend/apps/ssr/migrations/0001_initial.py\nbackend/apps/ssr/migrations/0002_initial.py\nbackend/apps/ssr/migrations/__init__.py\nbackend/apps/ssr/models.py\nbackend/apps/ssr/serializers.py\nbackend/apps/ssr/services/__init__.py\nbackend/apps/ssr/services/backward_compatibility.py\nbackend/apps/ssr/services/governance_service.py\nbackend/apps/ssr/services/ingestion_engine.py\nbackend/apps/ssr/services/ingestion_service.py\nbackend/apps/ssr/services/pdf_extraction.py\nbackend/apps/ssr/services/promotion_service.py\nbackend/apps/ssr/services/version_service.py\nbackend/apps/ssr/tasks/__init__.py\nbackend/apps/ssr/tasks/excel_ingestion.py\nbackend/apps/ssr/tasks/ingestion_tasks.py\nbackend/apps/ssr/tasks/pdf_ingestion.py\nbackend/apps/ssr/tests/test_explorer_views.py\nbackend/apps/ssr/tests/test_models.py\nbackend/apps/ssr/tests/test_promotion_service.py\nbackend/apps/tenant/apps.py\nbackend/apps/tenant/models.py\nbackend/apps/tender/__init__.py\nbackend/apps/tender/admin.py\nbackend/apps/tender/api/urls.py\nbackend/apps/tender/api/views.py\nbackend/apps/tender/apps.py\nbackend/apps/tender/migrations/0001_initial.py\nbackend/apps/tender/migrations/0002_initial.py\nbackend/apps/tender/migrations/__init__.py\nbackend/apps/tender/models.py\nbackend/apps/tender/serializers.py\nbackend/apps/tender/services/tender_service.py\nbackend/apps/tender/tests.py\nbackend/apps/tender/tests/test_services.py\nbackend/apps/tender/views.py\nbackend/apps/user/__init__.py\nbackend/apps/user/migrations/0001_initial.py\nbackend/apps/user/migrations/__init__.py\nbackend/apps/user/models.py\nbackend/apps/vision/__init__.py\nbackend/apps/vision/ai_services.py\nbackend/apps/vision/api.py\nbackend/apps/vision/apps.py\nbackend/apps/vision/migrations/0001_initial.py\nbackend/apps/vision/migrations/__init__.py\nbackend/apps/vision/models.py\nbackend/apps/vision/tasks.py\nbackend/apps/vision/urls.py\nbackend/apps/workflow/__init__.py\nbackend/apps/workflow/admin.py\nbackend/apps/workflow/api/urls.py\nbackend/apps/workflow/api/views.py\nbackend/apps/workflow/apps.py\nbackend/apps/workflow/migrations/0001_initial.py\nbackend/apps/workflow/migrations/__init__.py\nbackend/apps/workflow/models.py\nbackend/apps/workflow/serializers.py\nbackend/apps/workflow/services/workflow_service.py\nbackend/apps/workflow/tests.py\nbackend/apps/workflow/views.py\nbackend/config/__init__.py\nbackend/config/celery.py\nbackend/config/middleware.py\nbackend/config/settings.py\nbackend/config/tenant_utils.py\nbackend/config/urls.py\nbackend/config/wsgi.py\nbackend/conftest.py\nbackend/create_test_data.py\nbackend/manage.py\nbackend/scratch/generate_index_new.py\nbackend/seed_full.py\nbackend/seed_phase2.py\nbackend/seed_tender.py\ndocker-compose.yml\nfrontend/index.html\nfrontend/src/App.tsx\nfrontend/src/components/Billing/MeasurementBookCreator.tsx\nfrontend/src/components/CoPilot/CoPilotWidget.tsx\nfrontend/src/components/Dashboard.tsx\nfrontend/src/components/EstimateWizard/EstimateWizard.tsx\nfrontend/src/components/EstimateWizard/Step1BasicInfo.tsx\nfrontend/src/components/EstimateWizard/Step2SSRSelection.tsx\nfrontend/src/components/EstimateWizard/Step3BOQBuilder.tsx\nfrontend/src/components/EstimateWizard/Step4Review.tsx\nfrontend/src/components/Layout.tsx\nfrontend/src/components/SSR/SSRVersionDetails.tsx\nfrontend/src/components/SSR/SSRVersionManager.tsx\nfrontend/src/components/SSRExplorer/ExcelSheetView.tsx\nfrontend/src/components/SSRExplorer/PDFPageView.tsx\nfrontend/src/components/SSRExplorer/SSRExplorer.tsx\nfrontend/src/components/SSRExplorer/SearchResults.tsx\nfrontend/src/components/SSRExplorer/SourceFileList.tsx\nfrontend/src/components/Workflow/ApprovalDashboard.tsx\nfrontend/src/main.tsx\nfrontend/src/services/aiApi.ts\nfrontend/src/services/api.ts\nfrontend/src/services/billingApi.ts\nfrontend/src/services/estimateApi.ts\nfrontend/src/services/ssrApi.ts\nfrontend/src/services/workflowApi.ts\nfrontend/src/types/estimator.ts\nfrontend/src/types/ssr.ts\nfrontend/vite.config.ts\nverify_deployment.py\n```\n\n### File: ./README.md\n```md\n# InfraLedgerElite - Government Engineering ERP\n\nInfraLedgerElite is a production-grade, multi-tenant Engineering ERP\ndesigned for government infrastructure projects. It automates the entire\nlifecycle from Schedule of Rates (SSR) ingestion to Project Closure and\nDLP management, powered by Google Gemini AI and DuckDB analytics.\n\n## \ud83d\ude80 Quick Start (Dockerized Production)\n\n### Prerequisites\n- Docker & Docker Compose installed.\n- A **Google Gemini API Key** (for AI-powered estimation and CAD parsing).\n\n### Setup & Run\n1. **Clone the repository.**\n2. **Set your API Key**:\n   ```bash\n   export GEMINI_API_KEY=\"your_api_key_here\"\n   export SECRET_KEY=\"your-production-secret-key-here\"\n   ```\n3. **Launch the cluster**:\n   ```bash\n   docker-compose up --build\n   ```\n4. **Access the application**:\n   - **Frontend**: `http://localhost:3005`\n   - **Backend API**: `http://localhost:8005/api/v1/core/health/`\n\n---\n\n## \ud83d\udee0\ufe0f Local Development Setup\n\n### 1. Backend (Django + PostgreSQL)\n**Requirements**: Python 3.11+, PostgreSQL 15+.\n\n1. Navigate to the backend directory: `cd backend`\n2. Create virtual environment & install dependencies:\n   ```bash\n   python -m venv venv\n   source venv/bin/activate\n   pip install -r requirements.txt\n   ```\n3. **Environment Variables** (create a `.env` file):\n   ```\n   SECRET_KEY=your-local-dev-secret-key\n   DATABASE_URL=postgres://postgres:password@localhost:5432/infraredger\n   CELERY_BROKER_URL=redis://localhost:6379/0\n   GEMINI_API_KEY=your_gemini_key\n   DEBUG=True\n   ```\n4. **Migrations** (standard Django \u2014 NOT `migrate_schemas`):\n   ```bash\n   python manage.py migrate\n   ```\n5. **Create superuser**:\n   ```bash\n   python manage.py createsuperuser\n   ```\n6. **Load initial data**:\n   ```bash\n   python manage.py load_initial_data\n   ```\n7. **Run Server**:\n   ```bash\n   python manage.py runserver\n   ```\n\n### 2. Frontend (React + Vite)\n**Requirements**: Node.js 18+.\n\n1. Navigate to the frontend directory: `cd frontend`\n2. Install dependencies:\n   ```bash\n   npm install\n   ```\n3. **Run Dev Server**:\n   ```bash\n   npm run dev\n   ```\n4. **Access**: `http://localhost:5173`\n\n### 3. Background Workers (Celery)\nRequired for AI processing and DuckDB analytics syncing.\n\n1. Ensure Redis is running: `docker run -d -p 6379:6379 redis:7-alpine`\n2. Start Worker (ingestion queue):\n   ```bash\n   celery -A config worker -Q ingestion -l info --concurrency=2\n   ```\n3. Start Worker (default queue):\n   ```bash\n   celery -A config worker -Q default,celery -l info --concurrency=4\n   ```\n\n---\n\n## \ud83c\udfd7\ufe0f Architecture\n\n### Multi-Tenancy (FK-Based Isolation)\nTenancy is implemented via a `tenant` ForeignKey on every model pointing\nto `core.Client`. A `TenantMiddleware` resolves the current tenant from\nsubdomain or authenticated user. All ViewSets use `TenantScopedViewSetMixin`\nto enforce automatic filtering. No `django-tenants` dependency.\n\n### Intelligence Layer (Gemini AI)\n- **AutoCAD DXF Parsing**: Extracts structured BOQ items from CAD text.\n- **SSR Mapping**: Automatically maps messy Excel imports to the standard schema.\n- **Smart Assistant**: \"Plain English\" search interface for engineers.\n\n### Performance Layer (DuckDB OLAP)\nFinancial rollups and rate trends use a local DuckDB engine, synchronized\nvia Celery tasks to avoid blocking PostgreSQL.\n\n### Cost Control\n- Per-tenant daily AI cost limits (USD) to prevent credit burn.\n- Rate drift detection: automatic flagging of anomalous rate changes (>20%).\n\n---\n\n## \ud83d\udcdc License\nInternal Use Only - Proprietary Government Infrastructure Software.\n\n```\n\n### File: ./backend/apps/__init__.py\n```python\n\n\n```\n\n### File: ./backend/apps/ai_agent/__init__.py\n```python\n\n```\n\n### File: ./backend/apps/ai_agent/admin.py\n```python\nfrom django.contrib import admin\n\n# Register your models here.\n\n```\n\n### File: ./backend/apps/ai_agent/api/urls.py\n```python\nfrom django.urls import path, include\nfrom rest_framework.routers import DefaultRouter\nfrom .views import (\n    AIConversationViewSet, AIMessageViewSet,\n    SSRQueryViewSet\n)\n\nrouter = DefaultRouter()\nrouter.register(r'conversations', AIConversationViewSet, basename='ai-conversation')\nrouter.register(r'conversations/(?P<conversation_pk>\\d+)/messages', AIMessageViewSet, basename='ai-message')\nrouter.register(r'ssr-queries', SSRQueryViewSet, basename='ssr-query')\n\nurlpatterns = [\n    path('', include(router.urls)),\n]\n\n```\n\n### File: ./backend/apps/ai_agent/api/views.py\n```python\nfrom rest_framework import viewsets, status\nfrom rest_framework.decorators import action\nfrom rest_framework.permissions import IsAuthenticated\nfrom rest_framework.response import Response\n\nfrom apps.core.api.mixins import TenantScopedViewSetMixin\nfrom apps.core.api.responses import success_response, error_response\nfrom apps.ai_agent.models import AIConversation, AIMessage, AIKnowledgeBase\nfrom apps.ai_agent.serializers import (\n    AIConversationSerializer,\n    AIMessageSerializer,\n    AIKnowledgeBaseSerializer,\n)\nfrom apps.ai_agent.services.ai_service import AIService, SSRQueryService\n\n\nclass AIConversationViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):\n    queryset = AIConversation.objects.all()\n    serializer_class = AIConversationSerializer\n    permission_classes = [IsAuthenticated]\n\n    def get_queryset(self):\n        return AIConversation.objects.filter(\n            tenant=self.get_tenant(),\n            user=self.request.user,\n        ).order_by(\"-last_activity\")\n\n    @action(detail=True, methods=[\"post\"])\n    def send_message(self, request, pk=None):\n        conversation = self.get_object()\n        message_content = request.data.get(\"message\", \"\")\n\n        ai_service = AIService()\n        try:\n            ai_message = ai_service.send_message(\n                conversation, message_content, request.user\n            )\n            return success_response(AIMessageSerializer(ai_message).data)\n        except Exception as e:\n            return error_response(str(e))\n\n    @action(detail=False, methods=[\"post\"])\n    def new_conversation(self, request):\n        conversation_type = request.data.get(\"type\", \"general\")\n        title = request.data.get(\"title\", \"New Conversation\")\n\n        ai_service = AIService()\n        conversation = ai_service.create_conversation(\n            request.tenant, request.user, conversation_type, title\n        )\n\n        return success_response(\n            AIConversationSerializer(conversation).data,\n            status_code=status.HTTP_201_CREATED,\n        )\n\n\nclass AIMessageViewSet(TenantScopedViewSetMixin, viewsets.ReadOnlyModelViewSet):\n    queryset = AIMessage.objects.all()\n    serializer_class = AIMessageSerializer\n    permission_classes = [IsAuthenticated]\n\n    def get_queryset(self):\n        return AIMessage.objects.filter(\n            tenant=self.get_tenant(),\n            conversation_id=self.kwargs[\"conversation_pk\"],\n            conversation__user=self.request.user,\n        ).order_by(\"created_at\")\n\n\nclass SSRQueryViewSet(TenantScopedViewSetMixin, viewsets.ViewSet):\n    permission_classes = [IsAuthenticated]\n\n    @action(detail=False, methods=[\"post\"])\n    def find_items(self, request):\n        query = request.data.get(\"query\", \"\")\n        filters = request.data.get(\"filters\", {})\n\n        ai_service = AIService()\n        ssr_service = SSRQueryService(ai_service)\n\n        try:\n            items = ssr_service.find_ssr_items(request.tenant, query, filters)\n            from apps.ssr.serializers import SSRItemSerializer\n\n            retur

... TRUNCATED. Original file length: 697302 characters ...
```

### File: `scripts/setup_db.py`

```python
"""
InfraLedger Elite — DB Provisioning Utility (Python version)

Handles database creation and permission granting for the 
production-hardened multi-tenant system.
"""

import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import os
from dotenv import load_dotenv

def setup_database():
    load_dotenv()
    
    db_name = os.getenv("DATABASE_NAME", "elite_Z3")
    db_user = os.getenv("DATABASE_USER", "postgres")
    db_pass = os.getenv("DATABASE_PASSWORD", "postgres")
    db_host = os.getenv("DATABASE_HOST", "localhost")
    db_port = os.getenv("DATABASE_PORT", "5435")

    print(f"🚀 Provisioning database: {db_name} on {db_host}")

    try:
        # Connect to default 'postgres' database to create the new one
        conn = psycopg2.connect(
            dbname="postgres",
            user="postgres",
            password=db_pass,
            host=db_host,
            port=db_port
        )
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cur = conn.cursor()

        # Check if database exists
        cur.execute(f"SELECT 1 FROM pg_catalog.pg_database WHERE datname = %s", (db_name,))
        exists = cur.fetchone()
        
        if not exists:
            print(f"Creating database {db_name}...")
            cur.execute(f"CREATE DATABASE {db_name}")
        else:
            print(f"Database {db_name} already exists.")

        cur.close()
        conn.close()

        # Connect to the target database to grant permissions
        conn = psycopg2.connect(
            dbname=db_name,
            user="postgres",
            password=db_pass,
            host=db_host,
            port=db_port
        )
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cur = conn.cursor()

        print(f"🔐 Granting all permissions to user: {db_user}")
        
        # Grant permissions
        cur.execute(f"GRANT ALL PRIVILEGES ON DATABASE {db_name} TO {db_user}")
        cur.execute(f"GRANT ALL ON SCHEMA public TO {db_user}")
        cur.execute(f"ALTER DATABASE {db_name} OWNER TO {db_user}")
        
        # Ensure user can manage extensions and sequences (for the new hardening models)
        cur.execute(f"ALTER USER {db_user} CREATEDB")

        print("✨ Database setup successful.")
        cur.close()
        conn.close()

    except Exception as e:
        print(f"❌ Error during setup: {e}")
        exit(1)

if __name__ == "__main__":
    setup_database()

```

### File: `update_index.py`

```python
from pathlib import Path
from datetime import datetime

ROOT = Path(".").resolve()
OUT_DIR = ROOT / "code_index"

MAX_FILE_CHARS = 16000

EXCLUDE_DIRS = {
    ".git",
    ".idea",
    ".vscode",
    "node_modules",
    "venv",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "dist",
    "build",
    ".next",
    "coverage",
    "staticfiles",
    "media",
    "logs",
    "tmp",
    "temp",
    "code_index",
}

EXCLUDE_FILE_NAMES = {
    "FULLCODEINDEX.md",
    "FULLCODEINDEX.large.backup.md",
    "package-lock.json",
    "yarn.lock",
    "pnpm-lock.yaml",
    "db.sqlite3",
}

ALLOWED_EXTENSIONS = {
    ".py",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".json",
    ".md",
    ".yml",
    ".yaml",
    ".txt",
    ".env",
    ".example",
    ".css",
    ".scss",
    ".html",
    ".sql",
}

MODEL_HINTS = {
    "models.py",
    "serializers.py",
    "admin.py",
}

API_HINTS = {
    "views.py",
    "urls.py",
    "routes.py",
    "routers.py",
    "permissions.py",
    "middleware.py",
}

INGESTION_KEYWORDS = {
    "ingestion",
    "upload",
    "extract",
    "parser",
    "pdf",
    "excel",
    "workbook",
    "ocr",
    "markdown",
    "table",
    "celery",
    "task",
}

SCHEMA_KEYWORDS = {
    "schema",
    "dynamic_schema",
    "schema_service",
    "dynamic_schema_service",
    "structure",
    "header",
    "column",
    "datatype",
    "data_type",
    "mapping",
}


def is_hidden_or_excluded(path: Path) -> bool:
    try:
        parts = set(path.relative_to(ROOT).parts)
    except ValueError:
        return True

    if parts & EXCLUDE_DIRS:
        return True

    if path.name in EXCLUDE_FILE_NAMES:
        return True

    return False


def is_allowed_file(path: Path) -> bool:
    if not path.is_file():
        return False

    if is_hidden_or_excluded(path):
        return False

    if path.name in {".env", ".env.example"}:
        return True

    return path.suffix.lower() in ALLOWED_EXTENSIONS


def read_text_safe(path: Path) -> str:
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except Exception as exc:
        return f"[Could not read file: {exc}]"

    if len(text) > MAX_FILE_CHARS:
        return (
            text[:MAX_FILE_CHARS]
            + f"\n\n... TRUNCATED. Original file length: {len(text)} characters ..."
        )

    return text


def language_for(path: Path) -> str:
    suffix = path.suffix.lower()

    return {
        ".py": "python",
        ".js": "javascript",
        ".jsx": "jsx",
        ".ts": "typescript",
        ".tsx": "tsx",
        ".json": "json",
        ".md": "markdown",
        ".yml": "yaml",
        ".yaml": "yaml",
        ".txt": "text",
        ".env": "bash",
        ".example": "text",
        ".css": "css",
        ".scss": "scss",
        ".html": "html",
        ".sql": "sql",
    }.get(suffix, "text")


def relative(path: Path) -> str:
    return str(path.relative_to(ROOT)).replace("\\", "/")


def file_contains_any(path: Path, keywords: set[str]) -> bool:
    rel = relative(path).lower()
    name = path.name.lower()

    if any(keyword in rel or keyword in name for keyword in keywords):
        return True

    try:
        text = path.read_text(encoding="utf-8", errors="ignore").lower()
    except Exception:
        return False

    return any(keyword in text for keyword in keywords)


def collect_files() -> list[Path]:
    return sorted(
        [path for path in ROOT.rglob("*") if is_allowed_file(path)],
        key=lambda p: relative(p).lower(),
    )


def write_index(output_file: Path, title: str, files: list[Path]) -> None:
    lines = []

    lines.append(f"# {title}")
    lines.append("")
    lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"Project root: `{ROOT}`")
    lines.append(f"Files indexed: `{len(files)}`")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## File List")
    lines.append("")

    for file in files:
        lines.append(f"- `{relative(file)}`")

    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Source Code")
    lines.append("")

    for file in files:
        lang = language_for(file)
        content = read_text_safe(file)

        lines.append(f"### File: `{relative(file)}`")
        lines.append("")
        lines.append(f"```{lang}")
        lines.append(content)
        lines.append("```")
        lines.append("")

    output_file.write_text("\n".join(lines), encoding="utf-8")

    size_mb = output_file.stat().st_size / 1024 / 1024
    print(f"✅ Created {relative(output_file)} - {size_mb:.2f} MB")


def main() -> None:
    OUT_DIR.mkdir(exist_ok=True)

    files = collect_files()

    backend_files = [
        file for file in files
        if relative(file).startswith("backend/")
    ]

    frontend_files = [
        file for file in files
        if relative(file).startswith("frontend/")
    ]

    models_files = [
        file for file in backend_files
        if file.name in MODEL_HINTS
        or "/models/" in relative(file)
        or relative(file).endswith("/models.py")
    ]

    api_files = [
        file for file in backend_files
        if file.name in API_HINTS
        or "/api/" in relative(file).lower()
        or "/views/" in relative(file).lower()
        or "/routes/" in relative(file).lower()
        or "/serializers/" in relative(file).lower()
    ]

    ingestion_files = [
        file for file in backend_files
        if file_contains_any(file, INGESTION_KEYWORDS)
    ]

    schema_service_files = [
        file for file in files
        if file_contains_any(file, SCHEMA_KEYWORDS)
    ]

    write_index(
        OUT_DIR / "backend_index.md",
        "Backend Code Index",
        backend_files,
    )

    write_index(
        OUT_DIR / "frontend_index.md",
        "Frontend Code Index",
        frontend_files,
    )

    write_index(
        OUT_DIR / "models_index.md",
        "Models Code Index",
        models_files,
    )

    write_index(
        OUT_DIR / "api_index.md",
        "API Code Index",
        api_files,
    )

    write_index(
        OUT_DIR / "ingestion_index.md",
        "Ingestion Code Index",
        ingestion_files,
    )

    write_index(
        OUT_DIR / "schema_service_index.md",
        "Schema Service Code Index",
        schema_service_files,
    )

    summary = f"""# Code Index Summary

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Index Files

| File | Purpose |
|---|---|
| `backend_index.md` | Complete backend source index |
| `frontend_index.md` | Complete frontend source index |
| `models_index.md` | Django models, serializers, admin-related files |
| `api_index.md` | API views, URLs, routes, middleware, permissions |
| `ingestion_index.md` | Upload, Excel/PDF parsing, OCR, Celery, ingestion pipeline |
| `schema_service_index.md` | Dynamic schema, table structure, headers, columns, mapping logic |

## Recommended Usage

Use focused files instead of opening one massive `FULLCODEINDEX.md`.

Examples:

```text
Read code_index/ingestion_index.md and fix ingestion bugs.
Read code_index/schema_service_index.md and improve dynamic schema detection.
Read code_index/api_index.md and check API endpoint mismatch.
Read code_index/frontend_index.md and fix SSR Explorer rendering issue.
```
"""
    (OUT_DIR / "summary.md").write_text(summary, encoding="utf-8")
    print(f"✅ Created {relative(OUT_DIR / 'summary.md')}")

if __name__ == "__main__":
    main()

```
