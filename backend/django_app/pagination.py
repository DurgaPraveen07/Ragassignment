"""
Pagination configuration for REST API
"""

from rest_framework.pagination import PageNumberPagination


class BookPagination(PageNumberPagination):
    """
    Custom pagination for book list endpoint.
    
    Configuration:
    - page_size: 20 books per page
    - page_size_query_param: Allow clients to override via ?page_size=X
    - max_page_size: Don't allow more than 100 books per page
    """
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100
