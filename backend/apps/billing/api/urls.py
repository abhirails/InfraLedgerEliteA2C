from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    MeasurementBookViewSet, MBItemViewSet,
    RABillViewSet, RABillItemViewSet, DeductionViewSet
)

router = DefaultRouter()
router.register(r'measurement-books', MeasurementBookViewSet, basename='mb')
router.register(r'ra-bills', RABillViewSet, basename='ra-bill')
router.register(r'deductions', DeductionViewSet, basename='deduction')

urlpatterns = [
    path('', include(router.urls)),
    # Explicit nested routes to capture mb_pk and ra_bill_pk correctly
    path('measurement-books/<int:mb_pk>/items/', MBItemViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='mb-item-list'),
    path('measurement-books/<int:mb_pk>/items/<int:pk>/', MBItemViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='mb-item-detail'),
    
    path('ra-bills/<int:ra_bill_pk>/items/', RABillItemViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='ra-bill-item-list'),
    path('ra-bills/<int:ra_bill_pk>/items/<int:pk>/', RABillItemViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='ra-bill-item-detail'),
]
