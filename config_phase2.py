"""
Configuration for Book Processing Services

Centralized configuration for scraper and AI components.
"""

# ============================================================================
# SCRAPER CONFIGURATION
# ============================================================================

SCRAPER_CONFIG = {
    # Browser settings
    'browser': 'chrome',  # 'chrome' or 'firefox'
    'headless': True,     # Run without GUI
    'wait_time': 10,      # Max seconds to wait for elements
    
    # Retry settings
    'max_retries': 2,
    'retry_delay': 2,     # seconds
    
    # Browser options
    'disable_images': False,  # Disable image loading (faster)
    'user_agent': None,       # Custom user agent
}

# ============================================================================
# AI ENGINE CONFIGURATION
# ============================================================================

AI_ENGINE_CONFIG = {
    # LM Studio connection
    'base_url': 'http://localhost:1234/v1',
    'model': 'local-model',  # Any string, LM Studio doesn't validate
    'api_key': 'not-needed',
    
    # Model parameters
    'temperature': 0.7,        # 0.0 = deterministic, 1.0 = creative
    'max_tokens': 512,         # Max response length
    'summary_temperature': 0.5,  # Lower for summaries (more consistent)
    'genre_temperature': 0.2,    # Very low for genre (precise)
    
    # Retry settings
    'max_retries': 2,
    'retry_delay': 1,  # seconds
}

# ============================================================================
# BOOK PROCESSING ENGINE CONFIGURATION
# ============================================================================

PROCESSOR_CONFIG = {
    # Component settings
    'scraper': SCRAPER_CONFIG,
    'ai_engine': AI_ENGINE_CONFIG,
    
    # Processing options
    'ai_processing': True,     # Generate AI insights
    'batch_size': 5,           # Process N books at once
    'stop_on_error': False,    # Continue on errors
    
    # Timeouts
    'scraping_timeout': 30,    # seconds
    'ai_timeout': 60,          # seconds
}

# ============================================================================
# SUPPORTED GENRES
# ============================================================================

SUPPORTED_GENRES = [
    'Fiction',
    'Non-Fiction',
    'Mystery',
    'Thriller',
    'Romance',
    'Science Fiction',
    'Fantasy',
    'Historical',
    'Biography',
    'Self-Help',
    'Psychology',
    'Technology',
    'Business',
    'History',
    'Philosophy',
    'Other'
]

# ============================================================================
# HTML SELECTORS FOR SCRAPING
# ============================================================================

# These are tried in order - first match wins
HTML_SELECTORS = {
    'title': [
        'h1.book-title',
        'h1[class*="title"]',
        'h2.book-title',
        'article h1',
        'h1',
    ],
    'author': [
        'span.author',
        'div.author',
        'a.author-link',
        'span[class*="author"]',
        'p.author',
    ],
    'description': [
        'div.description',
        'div.book-description',
        'div[class*="description"]',
        'p.synopsis',
        'div[class*="synopsis"]',
    ],
    'rating': [
        'span.rating',
        'div.rating',
        'span[class*="rating"]',
    ],
}

# ============================================================================
# LOGGING CONFIGURATION
# ============================================================================

LOGGING_CONFIG = {
    'level': 'INFO',
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'file': 'logs/book_processing.log',
    'max_size_mb': 10,
    'backup_count': 5,
}

# ============================================================================
# DATABASE CONFIGURATION FOR STORAGE
# ============================================================================

DATABASE_CONFIG = {
    'engine': 'django.db.backends.mysql',
    'host': 'localhost',
    'port': 3306,
    'database': 'document_intelligence',
    'user': 'doc_user',
    'password': 'secure_password',
}
