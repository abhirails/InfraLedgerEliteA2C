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
