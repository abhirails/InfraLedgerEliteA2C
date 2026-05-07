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
from .ai_views import (
    AIMarkdownDatasetView, 
    AICategorizeMarkdownView,
    AITableCandidateViewSet,
    AINormalizedRowViewSet,
)

router = DefaultRouter()
router.register(r"source-files", SSRSourceFileViewSet, basename="ssr-source-file")
router.register(r"markdown-pages", SSRMarkdownPageViewSet, basename="ssr-markdown-page")
router.register(r"staging-items", SSRItemStagingViewSet, basename="ssr-staging-item")
router.register(r"versions", SSRVersionViewSet, basename="ssr-version")
router.register(r"items", SSRItemViewSet, basename="ssr-item")
router.register(r"file-datasets", FileDatasetViewSet, basename="ssr-file-dataset")
router.register(r"canonical-tables", SSRCanonicalTableViewSet, basename="ssr-canonical-table")
router.register(r"ingestion-tasks", SSRIngestionTaskViewSet, basename="ssr-ingestion-task")
router.register(r"ai-table-candidates", AITableCandidateViewSet, basename="ssr-ai-table-candidate")
router.register(r"ai-normalized-rows", AINormalizedRowViewSet, basename="ssr-ai-normalized-row")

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
        "source-files/<int:source_file_id>/ai-markdown-dataset/",
        AIMarkdownDatasetView.as_view(),
        name="ssr-source-file-ai-dataset",
    ),
    path(
        "source-files/<int:source_file_id>/ai-categorize-markdown/",
        AICategorizeMarkdownView.as_view(),
        name="ssr-source-file-ai-categorize",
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
        "staging-items/ai-reconstruct/",
        SSRItemStagingViewSet.as_view({"post": "ai_reconstruct"}),
        name="ssr-staging-ai-reconstruct",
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
