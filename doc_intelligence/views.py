from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .models import Book
from .serializers import (
    BookListSerializer,
    BookDetailSerializer,
    BookCreateUpdateSerializer,
    BookRecommendationSerializer
)


class BookPagination(PageNumberPagination):
    """
    Custom pagination for book list endpoint.
    Returns 20 books per page.
    """
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100


class BookViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Book model.
    
    Endpoints:
    - GET /api/books/: List all books (paginated)
    - GET /api/books/<id>/: Get book details
    - POST /api/books/process/: Process and add a new book (placeholder)
    - GET /api/books/<id>/recommend/: Get similar books (placeholder)
    """
    
    queryset = Book.objects.all()
    pagination_class = BookPagination
    
    def get_serializer_class(self):
        """
        Dynamically select serializer based on action.
        """
        if self.action == 'list':
            return BookListSerializer
        elif self.action == 'retrieve':
            return BookDetailSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return BookCreateUpdateSerializer
        elif self.action == 'recommend':
            return BookRecommendationSerializer
        return BookDetailSerializer
    
    def list(self, request, *args, **kwargs):
        """
        GET /api/books/
        
        List all books with pagination and optional filtering.
        
        Query Parameters:
        - search: Search by title, author, or genre
        - genre: Filter by genre
        - min_rating: Filter by minimum rating
        - page: Page number (default: 1)
        - page_size: Number of results per page (default: 20)
        
        Returns: Paginated list of books
        """
        queryset = self.filter_queryset(self.get_queryset())
        
        # Search functionality
        search_query = request.query_params.get('search', None)
        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query) |
                Q(author__icontains=search_query) |
                Q(genre__icontains=search_query)
            )
        
        # Genre filter
        genre = request.query_params.get('genre', None)
        if genre:
            queryset = queryset.filter(genre__icontains=genre)
        
        # Minimum rating filter
        try:
            min_rating = request.query_params.get('min_rating', None)
            if min_rating:
                min_rating = float(min_rating)
                queryset = queryset.filter(rating__gte=min_rating)
        except ValueError:
            pass  # Ignore invalid min_rating
        
        # Pagination
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def retrieve(self, request, *args, **kwargs):
        """
        GET /api/books/<id>/
        
        Retrieve detailed information about a specific book.
        
        URL Parameters:
        - id: Book ID
        
        Returns: Complete book details including description, summary, embedding
        """
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['get'])
    def recommend(self, request, pk=None):
        """
        GET /api/books/<id>/recommend/
        
        Get book recommendations based on vector similarity.
        This endpoint finds similar books using embeddings in the Vector DB.
        
        URL Parameters:
        - id: Book ID to find recommendations for
        
        Query Parameters:
        - limit: Number of recommendations (default: 5)
        
        Returns: List of similar books with similarity scores
        
        Note: This is a placeholder. Will be implemented with ChromaDB/FAISS.
        """
        book = self.get_object()
        limit = int(request.query_params.get('limit', 5))
        
        # TODO: Implement vector similarity search
        # This will use ChromaDB/FAISS to find similar books based on embeddings
        # Placeholder implementation: return random books for now
        
        similar_books = Book.objects.exclude(
            id=book.id
        ).order_by('-rating')[:limit]
        
        serializer = self.get_serializer(
            similar_books,
            many=True,
            context={'similarity_score': 0.85}
        )
        
        return Response({
            'book_id': book.id,
            'book_title': book.title,
            'recommendations': serializer.data,
            'note': 'Vector similarity implementation pending'
        }, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['post'])
    def process(self, request):
        """
        POST /api/books/process/
        
        Process a new book URL: scrape, generate AI insights, and create embeddings.
        
        Request Body:
        {
            "book_url": "https://example.com/book",
            "title": "Book Title",
            "author": "Author Name",
            "description": "Book description",
            "rating": 4.5,
            "reviews": 100
        }
        
        Returns: Created book with AI-generated summary and genre
        
        Note: This is a placeholder. Will be implemented with Selenium + LM Studio.
        """
        serializer = BookCreateUpdateSerializer(data=request.data)
        
        if serializer.is_valid():
            # TODO: Implement scraping and AI processing
            # 1. Validate and scrape URL with Selenium
            # 2. Generate summary using LM Studio
            # 3. Classify genre using LM Studio
            # 4. Create embedding using Sentence Transformers
            # 5. Store in Vector DB (ChromaDB/FAISS)
            
            book = serializer.save()
            
            return Response({
                'message': 'Book processing initiated',
                'book_id': book.id,
                'data': BookDetailSerializer(book).data,
                'note': 'Scraping and AI processing implementation pending'
            }, status=status.HTTP_201_CREATED)
        
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
