import json
import logging
from typing import Any, Dict, List, Optional

from django.conf import settings
from apps.ai_agent.services.ai_service import AIService

logger = logging.getLogger(__name__)


class AIMarkdownTableService:
    """
    Converts Markdown page content into categorized tabular data.

    Important:
    - AI output is treated as proposal, not final truth.
    - Raw markdown is always preserved.
    - Failed AI parsing should not break ingestion.
    """

    def __init__(self, ai_client=None):
        self.ai_client = ai_client or AIService()

    def build_prompt(self, markdown: str, page_number: int) -> str:
        return f"""
You are an expert civil engineering document parser.

The input is Markdown extracted from a PDF SSR / DSR / CSR / BOQ / estimate document.

Your task:
1. Detect whether the page contains tabular data.
2. Convert meaningful item rows into structured JSON tables.
3. Categorize each table based on content (e.g., material_rates, labour_rates, ssr_items, etc.).
4. Do not hallucinate missing values.
5. Preserve original row values.
6. If a row is unclear, include it with low confidence instead of dropping it.
7. Never use an item row as a header.
8. Headers may be missing. If missing, infer safe generic columns.
9. Return only valid JSON.

Page number: {page_number}

Expected JSON format:

{{
  "page_number": {page_number},
  "has_tables": true,
  "tables": [
    {{
      "title": "string",
      "category": "string",
      "confidence": 0.0,
      "columns": [
        {{
          "name": "sr_no",
          "label": "Sr. No.",
          "type": "integer",
          "source": "inferred|explicit"
        }}
      ],
      "rows": [
        {{
          "normalized": {{
            "sr_no": "string",
            "item_description": "string",
            "unit": "string",
            "rate": "string"
          }},
          "raw_cells": ["string"],
          "confidence": 0.0
        }}
      ]
    }}
  ]
}}

Markdown:

```md
{markdown}
```
"""

    def parse_ai_json(self, text: str) -> Dict[str, Any]:
        text = text.strip()

        # Handle markdown code blocks in response
        if text.startswith("```"):
            # Remove leading ```json or ```
            lines = text.split('\n')
            if lines[0].startswith("```"):
                lines = lines[1:]
            if lines[-1].startswith("```"):
                lines = lines[:-1]
            text = '\n'.join(lines).strip()

        try:
            return json.loads(text)
        except Exception:
            logger.exception("AI response was not valid JSON")
            # Try a very basic regex cleanup if needed, but for now just return error
            return {
                "has_tables": False,
                "tables": [],
                "error": "invalid_ai_json",
                "raw_response": text[:5000],
            }

    def categorize_page(self, markdown: str, page_number: int, tenant=None, user=None) -> Dict[str, Any]:
        prompt = self.build_prompt(markdown, page_number)

        if not self.ai_client:
            return {
                "page_number": page_number,
                "has_tables": False,
                "tables": [],
                "error": "ai_client_not_configured",
            }

        try:
            # We need to simulate a conversation for AIService
            # Or we can just use the underlying genai client directly
            # For simplicity and tracking, we'll use a temporary conversation if tenant/user provided
            if tenant and user:
                conv = self.ai_client.create_conversation(
                    tenant=tenant,
                    user=user,
                    conversation_type="ssr_analysis",
                    title=f"Page {page_number} Analysis"
                )
                ai_msg = self.ai_client.send_message(conv, prompt, user=user)
                response_text = ai_msg.content
            else:
                # Direct call to genai client if available
                if hasattr(self.ai_client, "_client") and self.ai_client._client:
                    response = self.ai_client._client.models.generate_content(
                        model="gemini-2.0-flash",
                        contents=prompt
                    )
                    response_text = response.text
                else:
                    return {
                        "page_number": page_number,
                        "has_tables": False,
                        "tables": [],
                        "error": "ai_client_unavailable",
                    }

            return self.parse_ai_json(response_text)
        except Exception as e:
            logger.exception("AI categorization failed for page %s", page_number)
            return {
                "page_number": page_number,
                "has_tables": False,
                "tables": [],
                "error": str(e),
            }

    def split_markdown_into_blocks(self, markdown: str, max_chars: int = 6000) -> List[str]:
        lines = markdown.splitlines()
        blocks = []
        current = []
        current_size = 0

        for line in lines:
            line_size = len(line)

            if current_size + line_size > max_chars and current:
                blocks.append("\n".join(current))
                current = []
                current_size = 0

            current.append(line)
            current_size += line_size

        if current:
            blocks.append("\n".join(current))

        return blocks
