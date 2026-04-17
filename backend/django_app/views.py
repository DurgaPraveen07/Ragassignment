"""
Django views for REST API
"""

from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from django.db import models

from .models import Book
from .serializers import (
    BookListSerializer,
    BookDetailSerializer,
    BookCreateUpdateSerializer,
    BookRecommendationSerializer,
)


class BookViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Book CRUD operations
    
    Provides:
    - GET /api/books/ - List all books
    - GET /api/books/<id>/ - Get single book
    - POST /api/books/ - Create book
    - PUT /api/books/<id>/ - Update book
    - DELETE /api/books/<id>/ - Delete book
    """
    
    queryset = Book.objects.all().order_by('-created_at')
    
    def get_serializer_class(self):
        """Return appropriate serializer based on action"""
        if self.action == 'list':
            return BookListSerializer
        elif self.action == 'retrieve':
            return BookDetailSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return BookCreateUpdateSerializer
        elif self.action == 'recommendations':
            return BookRecommendationSerializer
        return BookDetailSerializer
    
    def list(self, request, *args, **kwargs):
        """
        List books with pagination and search
        
        Query Parameters:
        - page: Page number (default: 1)
        - search: Search query
        """
        search = request.query_params.get('search', '')
        if search:
            self.queryset = self.queryset.filter(
                models.Q(title__icontains=search) |
                models.Q(author__icontains=search) |
                models.Q(description__icontains=search)
            )
        
        return super().list(request, *args, **kwargs)
    
    @action(detail=False, methods=['get'])
    def by_genre(self, request):
        """Get books filtered by genre"""
        genre = request.query_params.get('genre')
        if not genre:
            return Response(
                {'error': 'genre parameter required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        books = self.queryset.filter(genre=genre)
        serializer = self.get_serializer(books, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def top_rated(self, request):
        """Get top rated books"""
        limit = int(request.query_params.get('limit', 10))
        books = self.queryset.order_by('-rating')[:limit]
        serializer = self.get_serializer(books, many=True)
        return Response(serializer.data)
