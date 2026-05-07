from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ProjectEstimateViewSet, BOQItemViewSet,
    SSRItemSearchViewSet
)

router = DefaultRouter()
router.register(r'estimates', ProjectEstimateViewSet)
router.register(r'ssr-search', SSRItemSearchViewSet, basename='ssr-search')

urlpatterns = [
    path('', include(router.urls)),
    path('estimates/<int:estimate_pk>/boq-items/', BOQItemViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='boq-item-list'),
    path('estimates/<int:estimate_pk>/boq-items/<int:pk>/', BOQItemViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='boq-item-detail'),
]
