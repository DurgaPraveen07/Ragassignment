"""
URL routing for django_app
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views, views_rag

# Create router and register viewsets
router = DefaultRouter()
router.register(r'books', views.BookViewSet, basename='book')

# API endpoints
urlpatterns = [
    # REST API endpoints
    path('', include(router.urls)),
    
    # RAG endpoints
    path('chat/', views_rag.ChatViewSet.as_view({'post': 'create'}), name='chat-ask'),
    path('books/search/', views_rag.VectorSearchView.as_view(), name='vector-search'),
    path('books/embed/', views_rag.EmbedBooksView.as_view(), name='embed-books'),
]
