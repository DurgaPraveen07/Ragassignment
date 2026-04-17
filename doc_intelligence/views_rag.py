"""
Django views for RAG chat endpoint and book embedding management.

Endpoints:
    POST /api/chat/ - Query the RAG pipeline
    POST /api/books/embed/ - Generate embeddings for books
    GET /api/books/search/ - Vector similarity search
"""

import logging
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
    BookCreateUpdateSerializer
)

# Import RAG pipeline
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from rag.rag_pipeline import RAGPipeline
from embeddings.embedding_manager import EmbeddingManager

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global RAG pipeline instance (initialize once)
_rag_pipeline = None

def get_rag_pipeline():
    """Get or initialize RAG pipeline singleton."""
    global _rag_pipeline
    if _rag_pipeline is None:
        try:
            _rag_pipeline = RAGPipeline(
                lm_studio_url='http://localhost:1234/v1',
                embedding_backend='chromadb',
                top_k=5,
                temperature=0.7
            )
            
            # Validate connection
            if not _rag_pipeline._validate_lm_connection():
                logger.warning("LM Studio not available")
            
            logger.info("RAG pipeline initialized")
        except Exception as e:
            logger.error(f"Error initializing RAG pipeline: {e}")
            _rag_pipeline = None
    
    return _rag_pipeline


class ChatSerializer:
    """
    Serializer for chat endpoint request/response.
    Note: Using dict-based validation instead of DRF ModelSerializer
    since this doesn't map to a model.
    """
    
    @staticmethod
    def validate_query(data):
        """Validate chat query."""
        query = data.get('query', '').strip()
        
        if not query:
            raise ValueError("Query cannot be empty")
        
        if len(query) < 2:
            raise ValueError("Query must be at least 2 characters")
        
        if len(query) > 1000:
            raise ValueError("Query too long (max 1000 characters)")
        
        return query


class BookViewSet(viewsets.ModelViewSet):
    """
    Extended BookViewSet with RAG and embedding capabilities.
    """
    
    queryset = Book.objects.all()
    
    def get_serializer_class(self):
        """Dynamically select serializer based on action."""
        if self.action == 'list':
            return BookListSerializer
        elif self.action == 'retrieve':
            return BookDetailSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return BookCreateUpdateSerializer
        return BookDetailSerializer
    
    @action(detail=False, methods=['post'])
    def embed(self, request):
        """
        POST /api/books/embed/
        
        Generate embeddings for all books and store in vector DB.
        
        Request Body:
        {
            "force_regenerate": false  // Force regenerate even if exists
        }
        
        Returns: {
            "success": bool,
            "embedded_count": int,
            "message": str
        }
        """
        try:
            force_regenerate = request.data.get('force_regenerate', False)
            
            logger.info("Starting book embedding process...")
            
            # Get all books from database
            books = Book.objects.all().values(
                'id', 'title', 'author', 'description', 'summary', 'genre', 'rating'
            )
            
            if not books:
                return Response(
                    {
                        'success': False,
                        'error': 'No books to embed'
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Initialize embedding manager
            embedder = EmbeddingManager(
                vector_backend='chromadb',
                embedding_model='all-MiniLM-L6-v2'
            )
            
            # Convert to embedding format
            docs = []
            for book in books:
                doc = {
                    'id': str(book['id']),
                    'title': book['title'],
                    'author': book['author'],
                    'description': book['description'],
                    'summary': book['summary'],
                    'genre': book['genre'],
                    'rating': book['rating']
                }
                docs.append(doc)
            
            # Add to vector DB
            result = embedder.add_book_documents(docs)
            
            embedder.close()
            
            if result.get('success'):
                logger.info(f"Successfully embedded {result['count']} books")
                return Response(
                    {
                        'success': True,
                        'embedded_count': result['count'],
                        'message': f'Generated embeddings for {result["count"]} books'
                    },
                    status=status.HTTP_200_OK
                )
            else:
                logger.error(f"Embedding failed: {result.get('error')}")
                return Response(
                    {
                        'success': False,
                        'error': result.get('error', 'Embedding failed')
                    },
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        
        except Exception as e:
            logger.error(f"Error embedding books: {e}")
            return Response(
                {
                    'success': False,
                    'error': str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        """
        GET /api/books/search/
        
        Vector similarity search for books.
        
        Query Parameters:
        - q: Search query (required)
        - top_k: Number of results (default: 5, max: 20)
        
        Returns: {
            "success": bool,
            "query": str,
            "results": [
                {
                    "id": "...",
                    "title": "...",
                    "author": "...",
                    "relevance": 0.85
                }
            ]
        }
        """
        try:
            query = request.query_params.get('q', '').strip()
            top_k = int(request.query_params.get('top_k', 5))
            
            if not query:
                return Response(
                    {
                        'success': False,
                        'error': 'Search query required (use ?q=your_query)'
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            top_k = min(top_k, 20)  # Limit max results
            
            logger.info(f"Performing vector search for: {query}")
            
            # Initialize embedding manager
            embedder = EmbeddingManager()
            
            # Search
            results = embedder.search(query, top_k=top_k)
            
            # Format results
            formatted_results = []
            for result in results:
                metadata = result.get('metadata', {})
                
                # Calculate relevance (0-1 scale)
                distance = result.get('distance', 0)
                relevance = 1.0 / (1.0 + distance) if distance is not None else 0.0
                
                formatted_results.append({
                    'id': result['id'],
                    'title': metadata.get('title', 'Unknown'),
                    'author': metadata.get('author', 'Unknown'),
                    'genre': metadata.get('genre', 'Unknown'),
                    'relevance': relevance
                })
            
            embedder.close()
            
            return Response(
                {
                    'success': True,
                    'query': query,
                    'result_count': len(formatted_results),
                    'results': formatted_results
                },
                status=status.HTTP_200_OK
            )
        
        except Exception as e:
            logger.error(f"Error in vector search: {e}")
            return Response(
                {
                    'success': False,
                    'error': str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class ChatViewSet(viewsets.ViewSet):
    """
    Chat endpoint for RAG-powered Q&A.
    
    Endpoints:
        POST /api/chat/ - Query the RAG pipeline
    """
    
    @action(detail=False, methods=['post'])
    def ask(self, request):
        """
        POST /api/chat/ask/
        
        Query the RAG pipeline with a question about books.
        
        Request Body:
        {
            "query": "What mystery books do you recommend?",
            "top_k": 5,                    // Optional, default 5
            "include_context": false       // Optional, default false
        }
        
        Returns:
        {
            "success": bool,
            "query": str,
            "answer": str,
            "sources": [
                {
                    "id": "...",
                    "title": "...",
                    "author": "...",
                    "genre": "...",
                    "relevance": 0.85
                }
            ],
            "retrieved_count": int,
            "timestamp": "ISO timestamp"
        }
        
        Errors:
        - Query required
        - LM Studio not available
        - No relevant documents found
        - Error generating answer
        """
        try:
            # Validate request
            query = request.data.get('query', '').strip()
            top_k = int(request.data.get('top_k', 5))
            include_context = request.data.get('include_context', False)
            
            # Validate query
            ChatSerializer.validate_query({'query': query})
            
            # Limit top_k
            top_k = min(max(top_k, 1), 20)
            
            logger.info(f"Chat query: {query}")
            
            # Get RAG pipeline
            rag_pipeline = get_rag_pipeline()
            
            if rag_pipeline is None:
                logger.error("RAG pipeline not initialized")
                return Response(
                    {
                        'success': False,
                        'error': 'RAG system not available',
                        'answer': None,
                        'sources': []
                    },
                    status=status.HTTP_503_SERVICE_UNAVAILABLE
                )
            
            # Temporarily set top_k
            original_top_k = rag_pipeline.top_k
            rag_pipeline.top_k = top_k
            
            # Query RAG pipeline
            rag_response = rag_pipeline.query(query, include_context=include_context)
            
            # Restore original top_k
            rag_pipeline.top_k = original_top_k
            
            if not rag_response.get('success'):
                logger.warning(f"RAG query failed: {rag_response.get('error')}")
                return Response(
                    {
                        'success': False,
                        'error': rag_response.get('error', 'Query failed'),
                        'answer': None,
                        'sources': []
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Format response
            return Response(
                {
                    'success': True,
                    'query': rag_response['query'],
                    'answer': rag_response['answer'],
                    'sources': rag_response['sources'],
                    'retrieved_count': rag_response.get('retrieved_count', 0),
                    'timestamp': rag_response.get('timestamp')
                },
                status=status.HTTP_200_OK
            )
        
        except ValueError as e:
            logger.warning(f"Validation error: {e}")
            return Response(
                {
                    'success': False,
                    'error': str(e),
                    'answer': None,
                    'sources': []
                },
                status=status.HTTP_400_BAD_REQUEST
            )
        
        except Exception as e:
            logger.error(f"Unexpected error in chat: {e}")
            return Response(
                {
                    'success': False,
                    'error': 'Internal server error',
                    'answer': None,
                    'sources': []
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


# Initialize RAG pipeline on module load
logger.info("Initializing RAG system...")
get_rag_pipeline()
