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
