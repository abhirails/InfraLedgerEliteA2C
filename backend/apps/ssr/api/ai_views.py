import logging
from rest_framework import status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.decorators import action
from rest_framework import viewsets
from django.shortcuts import get_object_or_404

from apps.ssr.models import (
    SSRSourceFile,
    SSRMarkdownPage,
    SSRTableCandidate,
    SSRNormalizedTableRow,
)
from apps.ssr.tasks.ai_tasks import ai_categorize_markdown_pages_task

logger = logging.getLogger(__name__)

class AIMarkdownDatasetView(APIView):
    """
    Returns a comprehensive dataset of AI-categorized tables for a source file.
    """
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, source_file_id):
        source_file = get_object_or_404(SSRSourceFile, id=source_file_id)
        
        # Get all markdown pages with some metadata
        pages = SSRMarkdownPage.objects.filter(source_file=source_file).order_by("page_number")
        page_data = []
        for p in pages:
            page_data.append({
                "id": p.id,
                "page_number": p.page_number,
                "markdown": p.markdown_content[:200] + "...", # Summary
                "has_ai_tables": p.ai_candidates.exists(),
                "tables_count": p.ai_candidates.count(),
            })

        # Get all table candidates with their rows
        candidates = SSRTableCandidate.objects.filter(
            source_file=source_file
        ).prefetch_related("normalized_rows").order_by("page__page_number", "id")

        table_data = []
        total_rows = 0
        approved_rows = 0
        
        for c in candidates:
            rows = c.normalized_rows.all().order_by("row_index")
            row_list = []
            for r in rows:
                row_list.append({
                    "id": r.id,
                    "page_number": r.page_number,
                    "row_index": r.row_index,
                    "category": r.category,
                    "normalized_data": r.row_data,
                    "raw_cells": r.raw_row_data.get("cells", []),
                    "confidence": r.confidence,
                })
                total_rows += 1
            
            table_data.append({
                "id": c.id,
                "title": c.title,
                "category": c.category,
                "confidence": c.confidence,
                "detected_columns": c.detected_columns,
                "raw_markdown_block": c.raw_markdown_block,
                "page_number": c.page.page_number,
                "rows_count": rows.count(),
                "rows": row_list,
            })

        return Response({
            "source_file_id": source_file.id,
            "source_file_name": source_file.file_name,
            "status": source_file.upload_status,
            "pages": page_data,
            "tables": table_data,
            "summary": {
                "pages_count": pages.count(),
                "tables_count": len(table_data),
                "rows_count": total_rows,
                "approved_rows_count": approved_rows,
                "rejected_rows_count": 0,
            }
        })

class AICategorizeMarkdownView(APIView):
    """
    Triggers the AI categorization task for a source file.
    """
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, source_file_id):
        source_file = get_object_or_404(SSRSourceFile, id=source_file_id)
        
        # Trigger Celery task
        task = ai_categorize_markdown_pages_task.delay(source_file_id, user_id=request.user.id)
        
        return Response({
            "task_id": task.id,
            "status": "processing",
            "message": "AI categorization started in the background."
        })

class AITableCandidateViewSet(viewsets.GenericViewSet):
    permission_classes = [permissions.IsAuthenticated]
    queryset = SSRTableCandidate.objects.all()

    @action(detail=True, methods=["post"])
    def approve(self, request, pk=None):
        candidate = self.get_object()
        # Logic to mark as approved
        return Response({"status": "approved"})

    @action(detail=True, methods=["post"])
    def promote(self, request, pk=None):
        candidate = self.get_object()
        # Logic to promote to canonical SSR items
        # For now, just a mock
        return Response({"status": "promoted", "items_count": candidate.normalized_rows.count()})

class AINormalizedRowViewSet(viewsets.GenericViewSet):
    permission_classes = [permissions.IsAuthenticated]
    queryset = SSRNormalizedTableRow.objects.all()

    @action(detail=True, methods=["post"])
    def approve(self, request, pk=None):
        row = self.get_object()
        return Response({"status": "approved"})

    @action(detail=True, methods=["post"])
    def reject(self, request, pk=None):
        row = self.get_object()
        return Response({"status": "rejected"})
