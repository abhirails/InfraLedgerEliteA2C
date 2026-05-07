from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    TenderViewSet, TenderItemViewSet, ContractorViewSet,
    BidViewSet, BidItemViewSet, ComparativeStatementViewSet,
    WorkOrderViewSet
)

router = DefaultRouter()
router.register(r'tenders', TenderViewSet, basename='tender')
router.register(r'contractors', ContractorViewSet, basename='contractor')
router.register(r'bids', BidViewSet, basename='bid')
router.register(r'comparative-statements', ComparativeStatementViewSet, basename='comparative-statement')
router.register(r'work-orders', WorkOrderViewSet, basename='work-order')

urlpatterns = [
    path('', include(router.urls)),
    
    # Tender Items nested
    path('tenders/<int:tender_pk>/items/', TenderItemViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='tender-item-list'),
    path('tenders/<int:tender_pk>/items/<int:pk>/', TenderItemViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='tender-item-detail'),
    
    # Bid Items nested
    path('bids/<int:bid_pk>/items/', BidItemViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='bid-item-list'),
    path('bids/<int:bid_pk>/items/<int:pk>/', BidItemViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='bid-item-detail'),
]
