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
