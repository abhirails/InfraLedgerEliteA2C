from django.urls import path
from .api import SiteCaptureUploadView, SiteCaptureListView

urlpatterns = [
    path('upload/<int:project_id>/', SiteCaptureUploadView.as_view(), name='vision-upload'),
    path('captures/', SiteCaptureListView.as_view(), name='vision-list'),
]
