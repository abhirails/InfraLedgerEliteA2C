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
