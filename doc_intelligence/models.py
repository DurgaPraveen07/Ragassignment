from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone


class Book(models.Model):
    """
    Book model storing metadata for books from various sources.
    
    Fields:
    - title: Name of the book
    - author: Author(s) of the book
    - rating: Star rating (1-5)
    - reviews: Number of reviews/ratings
    - description: Full book description
    - summary: AI-generated brief summary
    - genre: AI-classified genre
    - book_url: Source URL for the book
    - embedding: Vector embedding stored as JSON (for Vector DB)
    - created_at: Timestamp when record was created
    - updated_at: Timestamp when record was last updated
    """
    
    title = models.CharField(
        max_length=500,
        help_text="Title of the book"
    )
    
    author = models.CharField(
        max_length=500,
        help_text="Author(s) of the book"
    )
    
    rating = models.FloatField(
        null=True,
        blank=True,
        validators=[MinValueValidator(0.0), MaxValueValidator(5.0)],
        help_text="Star rating (0-5)"
    )
    
    reviews = models.IntegerField(
        default=0,
        help_text="Number of reviews/ratings"
    )
    
    description = models.TextField(
        help_text="Full description of the book"
    )
    
    summary = models.TextField(
        null=True,
        blank=True,
        help_text="AI-generated brief summary"
    )
    
    genre = models.CharField(
        max_length=200,
        null=True,
        blank=True,
        help_text="AI-classified genre/category"
    )
    
    book_url = models.URLField(
        max_length=2000,
        unique=True,
        help_text="Source URL of the book"
    )
    
    embedding = models.JSONField(
        null=True,
        blank=True,
        help_text="Vector embedding for RAG (stored as list)"
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Timestamp when record was created"
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="Timestamp when record was last updated"
    )
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['title']),
            models.Index(fields=['genre']),
            models.Index(fields=['created_at']),
        ]
        verbose_name = "Book"
        verbose_name_plural = "Books"
    
    def __str__(self):
        return f"{self.title} by {self.author}"
    
    class JSONEncoder:
        """For serializing model to JSON"""
        def default(self, obj):
            if hasattr(obj, '__dict__'):
                return obj.__dict__
            raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")
