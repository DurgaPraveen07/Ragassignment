from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet
from .views_rag import ChatViewSet

# Create a router and register ViewSets
router = DefaultRouter()
router.register(r'books', BookViewSet, basename='book')
router.register(r'chat', ChatViewSet, basename='chat')

# URL patterns
urlpatterns = [
    path('', include(router.urls)),
]
