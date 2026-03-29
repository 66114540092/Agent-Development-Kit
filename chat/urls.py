from django.urls import include, path
from rest_framework.routers import DefaultRouter

from chat.views import ConversationViewSet, MessageViewSet, chat_ui

router = DefaultRouter()
router.register(r'conversations', ConversationViewSet)
router.register(r'messages', MessageViewSet)

urlpatterns = [
    path('ui/', chat_ui, name='chat_ui'),
    # chat interaction endpoints
    path('', include(router.urls)),
]
