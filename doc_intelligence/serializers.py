from rest_framework import serializers
from .models import Book


class BookListSerializer(serializers.ModelSerializer):
    """
    Serializer for listing books.
    Used by GET /api/books/ endpoint.
    """
    
    class Meta:
        model = Book
        fields = [
            'id',
            'title',
            'author',
            'rating',
            'reviews',
            'genre',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class BookDetailSerializer(serializers.ModelSerializer):
    """
    Serializer for book detail view.
    Used by GET /api/books/<id>/ endpoint.
    Includes full description, summary, and metadata.
    """
    
    class Meta:
        model = Book
        fields = [
            'id',
            'title',
            'author',
            'rating',
            'reviews',
            'description',
            'summary',
            'genre',
            'book_url',
            'embedding',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'embedding', 'created_at', 'updated_at']


class BookCreateUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating and updating books.
    Used by POST /api/books/process/ endpoint.
    """
    
    class Meta:
        model = Book
        fields = [
            'title',
            'author',
            'rating',
            'reviews',
            'description',
            'summary',
            'genre',
            'book_url'
        ]
    
    def validate_rating(self, value):
        """Validate rating is between 0 and 5"""
        if value is not None and (value < 0 or value > 5):
            raise serializers.ValidationError(
                "Rating must be between 0 and 5."
            )
        return value
    
    def validate_reviews(self, value):
        """Validate reviews count is non-negative"""
        if value < 0:
            raise serializers.ValidationError(
                "Reviews count cannot be negative."
            )
        return value


class BookRecommendationSerializer(serializers.ModelSerializer):
    """
    Serializer for book recommendations.
    Used by GET /api/books/<id>/recommend/ endpoint.
    Includes similarity score from vector search.
    """
    
    similarity_score = serializers.SerializerMethodField()
    
    class Meta:
        model = Book
        fields = [
            'id',
            'title',
            'author',
            'rating',
            'genre',
            'similarity_score',
            'created_at'
        ]
        read_only_fields = fields
    
    def get_similarity_score(self, obj):
        """
        Retrieve similarity score from context.
        This is populated by the view.
        """
        return self.context.get('similarity_score', 0.0)
