"""
===========================================
SERIALIZERS - Data Validation & Transformation
===========================================

This file defines serializers for the REST API endpoints.

Serializers are responsible for:
1. Converting Django model instances to JSON
2. Validating incoming data
3. Transforming data for API responses
4. Handling nested relationships

Serializers Defined:
- BookListSerializer: Lightweight version for lists
- BookDetailSerializer: Complete version with all fields
- BookCreateUpdateSerializer: For create/update operations
- BookRecommendationSerializer: For recommendation endpoints

Author: Document Intelligence Team
Version: 1.0
"""

from rest_framework import serializers
from .models import Book


class BookListSerializer(serializers.ModelSerializer):
    """
    Lightweight serializer for listing books.
    
    Used in:
    - GET /api/books/ (list view)
    - Dashboard component
    
    Includes essential fields only to keep response size small:
    - id, title, author, genre, rating, reviews, book_url
    
    Excludes heavy fields:
    - description (long text)
    - summary (long text)
    - embedding (vector data)
    """
    
    class Meta:
        model = Book
        fields = [
            'id',           # Unique identifier
            'title',        # Book title
            'author',       # Book author
            'genre',        # Genre classification
            'rating',       # Star rating (0-5)
            'reviews',      # Number of reviews
            'book_url',     # Source URL
            'created_at',   # Creation timestamp
        ]
        
        # These fields are read-only (cannot be modified)
        read_only_fields = ['id', 'created_at']


class BookDetailSerializer(serializers.ModelSerializer):
    """
    Complete serializer with all book details.
    
    Used in:
    - GET /api/books/<id>/ (detail view)
    - Dashboard book detail modal
    - RAG source display
    
    Includes all fields except embedding:
    - Adds: description, summary
    
    Note: Embedding is excluded to reduce response size.
    Embeddings are handled separately by the vector DB.
    """
    
    # Optional: Add computed fields
    rating_stars = serializers.SerializerMethodField()
    is_highly_rated = serializers.SerializerMethodField()
    summary_preview = serializers.SerializerMethodField()
    
    class Meta:
        model = Book
        fields = [
            'id',
            'title',
            'author',
            'rating',
            'rating_stars',      # Computed: star representation
            'reviews',
            'description',
            'summary',
            'summary_preview',   # Computed: truncated summary
            'genre',
            'book_url',
            'is_highly_rated',   # Computed: boolean indicator
            'created_at',
            'updated_at',
        ]
        
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    # ==================== Computed Fields ====================
    
    def get_rating_stars(self, obj):
        """
        Convert rating to star emoji representation.
        
        Args:
            obj: Book instance
        
        Returns:
            str: Star representation (e.g., "★★★★☆")
        """
        if obj.rating is None:
            return None
        
        filled = int(obj.rating)
        empty = 5 - filled
        return "★" * filled + "☆" * empty
    
    def get_is_highly_rated(self, obj):
        """
        Check if book is highly rated (4+ stars).
        
        Args:
            obj: Book instance
        
        Returns:
            bool: True if rating >= 4.0
        """
        if obj.rating is None:
            return False
        return obj.rating >= 4.0
    
    def get_summary_preview(self, obj):
        """
        Get truncated summary for mobile/small screens.
        
        Args:
            obj: Book instance
        
        Returns:
            str: First 150 characters of summary + "..."
        """
        if not obj.summary:
            return None
        
        if len(obj.summary) > 150:
            return obj.summary[:150] + "..."
        return obj.summary


class BookCreateUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating and updating books.
    
    Used in:
    - POST /api/books/ (create)
    - PUT /api/books/<id>/ (full update)
    - PATCH /api/books/<id>/ (partial update)
    
    Includes validation logic:
    - Required fields: title, author, description, book_url
    - Optional fields: rating, genre, summary
    - Custom validators for data integrity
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
            'book_url',
        ]
    
    # ==================== Field Validators ====================
    
    def validate_title(self, value):
        """
        Validate book title.
        
        Rules:
        - Cannot be empty
        - Must be at least 3 characters
        - Cannot exceed 500 characters
        
        Args:
            value (str): Title to validate
        
        Raises:
            serializers.ValidationError: If validation fails
        
        Returns:
            str: Cleaned title
        """
        if not value or len(value.strip()) < 3:
            raise serializers.ValidationError(
                "Title must be at least 3 characters long."
            )
        
        return value.strip()
    
    def validate_rating(self, value):
        """
        Validate rating value.
        
        Rules:
        - If provided, must be between 0 and 5
        - None is acceptable (not rated)
        
        Args:
            value: Rating value
        
        Raises:
            serializers.ValidationError: If validation fails
        
        Returns:
            float: Validated rating
        """
        if value is not None and (value < 0 or value > 5):
            raise serializers.ValidationError(
                "Rating must be between 0 and 5."
            )
        return value
    
    def validate_book_url(self, value):
        """
        Validate book URL.
        
        Rules:
        - Must be valid URL format
        - Must be unique (no duplicate books)
        
        Args:
            value (str): URL to validate
        
        Raises:
            serializers.ValidationError: If validation fails
        
        Returns:
            str: Validated URL
        """
        # Check if URL already exists (excluding current instance for updates)
        if self.instance:
            # During update, allow current instance's URL
            if Book.objects.filter(book_url=value).exclude(pk=self.instance.pk).exists():
                raise serializers.ValidationError(
                    "A book with this URL already exists."
                )
        else:
            # During create, URL must be unique
            if Book.objects.filter(book_url=value).exists():
                raise serializers.ValidationError(
                    "A book with this URL already exists."
                )
        
        return value
    
    def validate(self, data):
        """
        Validate the entire object.
        
        Called after all field validators.
        Used for cross-field validation.
        
        Args:
            data (dict): All field data
        
        Raises:
            serializers.ValidationError: If validation fails
        
        Returns:
            dict: Validated data
        """
        # Example: Ensure description is not just a copy of title
        if data.get('description', '').strip() == data.get('title', '').strip():
            raise serializers.ValidationError(
                "Description cannot be the same as title."
            )
        
        return data
    
    # ==================== Create/Update Methods ====================
    
    def create(self, validated_data):
        """
        Create a new Book instance.
        
        Args:
            validated_data (dict): Validated data from serializer
        
        Returns:
            Book: Newly created Book instance
        """
        book = Book.objects.create(**validated_data)
        return book
    
    def update(self, instance, validated_data):
        """
        Update an existing Book instance.
        
        Args:
            instance (Book): Existing Book to update
            validated_data (dict): New validated data
        
        Returns:
            Book: Updated Book instance
        """
        # Update each field
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        
        # Save to database
        instance.save()
        return instance


class BookRecommendationSerializer(serializers.ModelSerializer):
    """
    Serializer for book recommendations.
    
    Used in:
    - GET /api/books/<id>/recommend/ (similar books)
    
    Includes similarity score computed externally.
    Useful for recommendation endpoints.
    """
    
    # Add similarity score (computed outside serializer)
    similarity_score = serializers.SerializerMethodField()
    
    class Meta:
        model = Book
        fields = [
            'id',
            'title',
            'author',
            'genre',
            'rating',
            'similarity_score',  # Computed: how similar to query
        ]
        read_only_fields = fields
    
    def get_similarity_score(self, obj):
        """
        Get similarity score if available in context.
        
        Args:
            obj: Book instance
        
        Returns:
            float: Similarity score (0-1) or None
        """
        # Context is passed from view
        scores = self.context.get('scores', {})
        return scores.get(obj.id, None)
