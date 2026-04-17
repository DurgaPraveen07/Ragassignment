"""
Django admin configuration for django_app
"""

from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    """Admin interface for Book model"""
    
    list_display = ('title', 'author', 'genre', 'rating', 'reviews', 'created_at')
    list_filter = ('genre', 'rating', 'created_at')
    search_fields = ('title', 'author', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Book Information', {
            'fields': ('title', 'author', 'description', 'genre')
        }),
        ('Metadata', {
            'fields': ('rating', 'reviews', 'book_url', 'summary')
        }),
        ('AI Content', {
            'fields': ('embedding',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def get_queryset(self, request):
        """Optimize queryset with select_related"""
        return super().get_queryset(request).order_by('-created_at')
