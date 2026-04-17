# Phase 2: Quick Reference Guide

## File Structure

```
ASSIGNMENT/
├── scrapers/
│   ├── __init__.py
│   └── book_scraper.py           # Selenium-based web scraper
├── ai_engine/
│   ├── __init__.py
│   └── ai_insights.py             # LM Studio integration (OpenAI format)
├── processors/
│   ├── __init__.py
│   └── book_processor.py           # Main processing engine
├── config_phase2.py               # Configuration for all components
└── PHASE2.md                      # Detailed documentation
```

## Prerequisites

1. **LM Studio Running**
   - Download: https://lmstudio.ai/
   - Download a model (e.g., Mistral 7B, Neural-Chat, etc.)
   - Start the server (should listen on http://localhost:1234)

2. **Python Packages**
   ```bash
   pip install openai>=1.0.0
   # Other dependencies already in requirements.txt
   ```

3. **Verify LM Studio**
   ```bash
   curl http://localhost:1234/v1/models
   ```

## Quick Start

### 1. Test Scraper Alone

```python
from scrapers.book_scraper import BookScraper

with BookScraper() as scraper:
    book = scraper.scrape_book('https://example.com/book')
    print(f"Title: {book['title']}")
    print(f"Author: {book['author']}")
    print(f"Description: {book['description'][:100]}...")
```

### 2. Test AI Engine Alone

```python
from ai_engine.ai_insights import AIInsights

ai = AIInsights()

# Verify connection
if not ai._validate_connection():
    print("ERROR: LM Studio not running")
    exit(1)

description = "A gripping thriller about a detective uncovering government secrets..."

summary = ai.generate_summary(description)
genre = ai.generate_genre(description)

print(f"Genre: {genre}")
print(f"Summary: {summary}")
```

### 3. Full Pipeline

```python
from processors.book_processor import BookProcessingEngine

with BookProcessingEngine() as engine:
    # Validate
    if not engine.validate_connection():
        print("ERROR: LM Studio not running")
        exit(1)
    
    # Process
    result = engine.process_book_url('https://example.com/book')
    
    # Display
    if result['success']:
        print(f"Title: {result['title']}")
        print(f"Genre: {result['genre']}")
        print(f"Summary: {result['summary']}")
        print(f"Time: {result['processing_time']:.2f}s")
    else:
        print(f"Error: {result['errors']}")
```

### 4. Batch Processing

```python
from processors.book_processor import BookProcessingEngine

urls = [
    'https://example.com/book1',
    'https://example.com/book2',
    'https://example.com/book3',
]

with BookProcessingEngine() as engine:
    report = engine.process_batch_with_report(urls)
    
    print(f"Processed: {report['successful']}/{report['total_urls']}")
    print(f"Success Rate: {report['success_rate']:.1f}%")
    print(f"Genres: {report['genres_distribution']}")
    print(f"Total Time: {report['total_processing_time']:.2f}s")
```

## Component Details

### BookScraper

**Initialization:**
```python
BookScraper(
    browser='chrome',      # 'chrome' or 'firefox'
    wait_time=10,          # seconds
    headless=True          # Run without GUI
)
```

**Methods:**
```python
scraper.scrape_book(url)                    # Single book
scraper.scrape_multiple_books([urls])       # Multiple books
scraper.close()                             # Cleanup
```

**Output:**
```python
{
    'title': str,
    'author': str,
    'description': str,
    'rating': Optional[str],
    'reviews': Optional[str],
    'url': str
}
```

### AIInsights

**Initialization:**
```python
AIInsights(
    base_url='http://localhost:1234/v1',
    model='local-model',
    temperature=0.7,
    max_tokens=512
)
```

**Methods:**
```python
ai.generate_summary(description)        # Generate summary
ai.generate_genre(description)          # Classify genre
ai.generate_insights(description)       # Both (faster)
ai.process_book_description(title, desc) # Full processing
```

**Output:**
```python
# Summary
"A gripping thriller about..."

# Genre
"Thriller"

# Insights
{
    'summary': "...",
    'genre': "Thriller"
}

# Full processing
{
    'title': "...",
    'description': "...",
    'summary': "...",
    'genre': "..."
}
```

### BookProcessingEngine

**Initialization:**
```python
BookProcessingEngine(
    scraper_browser='chrome',
    scraper_timeout=10,
    headless=True,
    lm_studio_url='http://localhost:1234/v1',
    ai_temperature=0.7
)
```

**Methods:**
```python
engine.validate_connection()                # Check LM Studio
engine.process_book_url(url)               # Single book
engine.process_multiple_urls([urls])       # Multiple books
engine.process_batch_with_report([urls])   # Batch with stats
engine.cleanup()                           # Cleanup resources
```

**Output:**
```python
# Single book
{
    'success': bool,
    'title': str,
    'author': str,
    'description': str,
    'rating': Optional[str],
    'reviews': Optional[str],
    'summary': Optional[str],
    'genre': Optional[str],
    'processing_time': float,
    'errors': [str]
}

# Batch report
{
    'total_urls': int,
    'successful': int,
    'failed': int,
    'success_rate': float,
    'genres_distribution': {genre: count},
    'average_processing_time': float,
    'total_processing_time': float,
    'results': [result_dicts]
}
```

## Configuration

Edit `config_phase2.py`:

```python
# Scraper
SCRAPER_CONFIG = {
    'browser': 'chrome',
    'headless': True,
    'wait_time': 10,
}

# AI Engine
AI_ENGINE_CONFIG = {
    'base_url': 'http://localhost:1234/v1',
    'temperature': 0.7,
    'max_tokens': 512,
}

# Supported genres
SUPPORTED_GENRES = [
    'Fiction', 'Non-Fiction', 'Mystery', 'Thriller',
    'Romance', 'Science Fiction', 'Fantasy', 'Historical',
    'Biography', 'Self-Help', 'Psychology', 'Technology',
    'Business', 'History', 'Philosophy', 'Other'
]
```

## Testing Commands

### 1. Verify Setup
```bash
# Test LM Studio
curl http://localhost:1234/v1/models

# Test Python imports
python -c "from scrapers.book_scraper import BookScraper; print('✓ Scraper')"
python -c "from ai_engine.ai_insights import AIInsights; print('✓ AI')"
python -c "from processors.book_processor import BookProcessingEngine; print('✓ Engine')"
```

### 2. Run Component Tests
```bash
# Test scraper
python scrapers/book_scraper.py

# Test AI
python ai_engine/ai_insights.py

# Test engine
python processors/book_processor.py
```

### 3. Integration Test
```python
# Create test_phase2.py
from processors.book_processor import BookProcessingEngine

engine = BookProcessingEngine()
if engine.validate_connection():
    print("✓ All systems ready for Phase 2!")
else:
    print("✗ Connection error")
```

## HTML Structure for Scraping

The scraper looks for standard HTML elements. Ensure target pages have:

```html
<!-- Title -->
<h1 class="book-title">Book Title</h1>

<!-- Author -->
<span class="author">Author Name</span>

<!-- Description -->
<div class="description">
    Book description text...
</div>

<!-- Rating (optional) -->
<span class="rating">4.5</span>

<!-- Review Count (optional) -->
<span class="review-count">1,234 reviews</span>
```

The scraper is flexible and tries multiple selectors if standard ones don't match.

## Logging

All components produce detailed logs:

```python
import logging
logging.basicConfig(level=logging.DEBUG)

# Now see detailed debug messages
```

Log levels:
- `DEBUG`: Detailed internal state
- `INFO`: Major operations
- `WARNING`: Unexpected but recoverable issues
- `ERROR`: Failed operations

## Performance Tips

1. **Faster Scraping**
   - Reduce `wait_time` if pages load quickly
   - Use `headless=True`
   - Disable images for simpler pages

2. **Faster AI**
   - Lower `max_tokens` (128-256)
   - Lower `temperature` (0.1-0.3)
   - Use combined `generate_insights()` instead of separate methods

3. **Batch Processing**
   - Use `process_batch_with_report()` for efficiency
   - Process similar pages together
   - Use context manager for cleanup

## Error Handling

All components have built-in retry logic:

```
Scraper: 2 retries with backoff
AI: 2 retries with exponential backoff
Engine: Continues on errors (configurable)
```

## Next Steps

1. Test each component individually
2. Run integration tests
3. Customize HTML selectors for your target sites
4. Proceed to Phase 3 (Vector embeddings & RAG)

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `Cannot connect to LM Studio` | Start LM Studio, verify port 1234 |
| `Element not found` | Increase `wait_time`, check HTML structure |
| `LLM response invalid` | Lower `temperature`, reduce `max_tokens` |
| `Timeout error` | Increase `scraper_timeout` |
| `Memory error` | Disable images, reduce batch size |

## Files Summary

✅ **scrapers/book_scraper.py** (350+ lines)
- Complete Selenium implementation
- Multi-browser support
- Flexible selectors
- Error handling

✅ **ai_engine/ai_insights.py** (350+ lines)
- OpenAI-compatible client
- Summary & genre generation
- Connection validation
- Retry logic

✅ **processors/book_processor.py** (300+ lines)
- Main orchestration engine
- Batch processing
- Statistics collection
- Context manager support

✅ **config_phase2.py** (150+ lines)
- Centralized configuration
- HTML selectors
- Model parameters
- Logging settings

✅ **PHASE2.md** (400+ lines)
- Complete documentation
- Usage examples
- Architecture details
- Troubleshooting guide
