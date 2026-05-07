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
