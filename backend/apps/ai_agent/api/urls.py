from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    AIConversationViewSet, AIMessageViewSet,
    SSRQueryViewSet
)

router = DefaultRouter()
router.register(r'conversations', AIConversationViewSet, basename='ai-conversation')
router.register(r'ssr-queries', SSRQueryViewSet, basename='ssr-query')

urlpatterns = [
    path('', include(router.urls)),
    path('conversations/<int:conversation_pk>/messages/', AIMessageViewSet.as_view({
        'get': 'list'
    }), name='ai-message-list'),
    path('conversations/<int:conversation_pk>/messages/<int:pk>/', AIMessageViewSet.as_view({
        'get': 'retrieve'
    }), name='ai-message-detail'),
]
