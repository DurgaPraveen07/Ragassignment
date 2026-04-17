from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    """
    Admin interface for managing books.
    """
    
    list_display = (
        'title',
        'author',
        'rating',
        'reviews',
        'genre',
        'created_at'
    )
    
    list_filter = (
        'genre',
        'rating',
        'created_at',
        'updated_at'
    )
    
    search_fields = (
        'title',
        'author',
        'genre',
        'description'
    )
    
    readonly_fields = (
        'id',
        'embedding',
        'created_at',
        'updated_at'
    )
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'author', 'book_url')
        }),
        ('Rating & Reviews', {
            'fields': ('rating', 'reviews')
        }),
        ('Content', {
            'fields': ('description', 'summary')
        }),
        ('AI Processing', {
            'fields': ('genre', 'embedding')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
