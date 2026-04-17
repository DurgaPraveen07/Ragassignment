# Phase 2: Scraper & AI Insights

Complete implementation of the book scraping and AI insights generation pipeline.

## Overview

Phase 2 comprises three main components:

1. **Book Scraper** (`scrapers/book_scraper.py`) - Selenium-based web scraper
2. **AI Insights Generator** (`ai_engine/ai_insights.py`) - LM Studio integration
3. **Processing Engine** (`processors/book_processor.py`) - Orchestrates both

## Architecture

```
BookProcessingEngine (Main Service)
├── BookScraper (Selenium)
│   ├── Chrome/Firefox WebDriver
│   ├── HTML element detection
│   └── Error handling & retries
└── AIInsights (OpenAI-compatible)
    ├── LM Studio connection
    ├── Summary generation
    └── Genre classification
```

## Installation & Setup

### 1. Prerequisites

```bash
# Ensure MySQL is running
# Ensure LM Studio is installed and running at http://localhost:1234

# Note: For Chrome scraper, chromedriver is auto-handled by selenium
# For Firefox, geckodriver is auto-handled by selenium
```

### 2. Install Additional Dependencies

```bash
# Activate virtual environment
cd c:\Users\durga\OneDrive\Desktop\ASSIGNMENT
venv\Scripts\activate

# Install OpenAI library (for LM Studio integration)
pip install openai>=1.0.0

# Requirements.txt already includes selenium, beautifulsoup4, torch, transformers
```

### 3. Start LM Studio

```bash
# Start LM Studio application
# It should listen on http://localhost:1234

# Download a model in LM Studio (e.g., Mistral 7B, Neural-Chat, etc.)
# Start the server

# Verify it's running:
curl http://localhost:1234/v1/models
```

## Component Details

### 1. BookScraper

Extracts book information from generic webpages using Selenium.

**Key Features:**
- Multi-browser support (Chrome/Firefox)
- Flexible HTML selector matching
- Automatic WebDriver handling
- Headless mode for servers
- Context manager support
- Error handling with retries

**Selectors Tried (in order):**
- Title: h1.book-title, h1[class*="title"], h2, article h1, h1
- Author: span.author, div.author, a.author-link, span[class*="author"], p.author
- Description: div.description, div.book-description, div[class*="description"], etc.
- Rating: span.rating, div.rating, span[class*="rating"]
- Reviews: span.review-count, span[class*="review"]

**Usage:**

```python
from scrapers.book_scraper import BookScraper

# Single book
scraper = BookScraper(browser='chrome', wait_time=10, headless=True)
try:
    book_data = scraper.scrape_book('https://example.com/book')
    print(book_data)
    # Returns: {
    #     'title': '...',
    #     'author': '...',
    #     'description': '...',
    #     'rating': '...',
    #     'reviews': '...',
    #     'url': '...'
    # }
finally:
    scraper.close()

# Or using context manager
with BookScraper(browser='chrome') as scraper:
    book = scraper.scrape_book('https://example.com/book')
    # Automatically closed

# Multiple books
scraper = BookScraper()
books = scraper.scrape_multiple_books([url1, url2, url3])
scraper.close()
```

### 2. AIInsights

Generates AI-powered summaries and genre classifications using LM Studio.

**Key Features:**
- OpenAI-compatible API (works with LM Studio)
- Separate and combined generation methods
- Configurable temperature for creativity
- Automatic JSON parsing
- Fallback mechanisms
- Connection validation

**Supported Genres:**
Fiction, Non-Fiction, Mystery, Thriller, Romance, Science Fiction, Fantasy, Historical, Biography, Self-Help, Psychology, Technology, Business, History, Philosophy, Other

**Usage:**

```python
from ai_engine.ai_insights import AIInsights

ai_insights = AIInsights(
    base_url='http://localhost:1234/v1',
    model='local-model',
    temperature=0.7,
    max_tokens=512
)

# Validate connection
if not ai_insights._validate_connection():
    print("Cannot connect to LM Studio")
    exit(1)

description = "Book description text..."

# Generate summary
summary = ai_insights.generate_summary(description)
print(f"Summary: {summary}")

# Generate genre
genre = ai_insights.generate_genre(description)
print(f"Genre: {genre}")

# Generate both (more efficient - single LLM call)
insights = ai_insights.generate_insights(description)
print(f"Summary: {insights['summary']}")
print(f"Genre: {insights['genre']}")

# Process complete book
result = ai_insights.process_book_description("Book Title", description)
print(result)
```

### 3. BookProcessingEngine

Main service that orchestrates scraping and AI processing.

**Key Features:**
- Single book processing
- Batch processing with reports
- Error handling and recovery
- Processing time tracking
- Statistics collection
- Context manager support

**Usage:**

```python
from processors.book_processor import BookProcessingEngine

# Initialize
engine = BookProcessingEngine(
    scraper_browser='chrome',
    scraper_timeout=10,
    headless=True,
    lm_studio_url='http://localhost:1234/v1',
    ai_temperature=0.7
)

# Validate connection
if not engine.validate_connection():
    print("LM Studio not running")
    exit(1)

# Process single book
result = engine.process_book_url(
    'https://example.com/book',
    ai_processing=True
)

if result['success']:
    print(f"Title: {result['title']}")
    print(f"Genre: {result['genre']}")
    print(f"Summary: {result['summary']}")
    print(f"Processing time: {result['processing_time']:.2f}s")
else:
    print(f"Error: {result['errors']}")

# Process multiple books
urls = ['url1', 'url2', 'url3']
results = engine.process_multiple_urls(urls, ai_processing=True)

for result in results:
    if result['success']:
        print(f"✓ {result['title']} - {result['genre']}")
    else:
        print(f"✗ Error: {result['errors']}")

# Process batch with report
report = engine.process_batch_with_report(urls)
print(f"Success rate: {report['success_rate']:.1f}%")
print(f"Genres: {report['genres_distribution']}")
print(f"Total time: {report['total_processing_time']:.2f}s")

# Using context manager (recommended)
with BookProcessingEngine() as engine:
    result = engine.process_book_url('https://example.com/book')
    # Automatically cleanup
```

## Complete Examples

### Example 1: Process a Single Book

```python
from processors.book_processor import BookProcessingEngine

with BookProcessingEngine() as engine:
    # Validate connection first
    if not engine.validate_connection():
        print("Error: LM Studio not running at http://localhost:1234")
        exit(1)
    
    # Process book
    result = engine.process_book_url('https://www.goodreads.com/book/show/123456')
    
    # Display results
    if result['success']:
        print("Book Processing Results:")
        print("=" * 50)
        print(f"Title: {result['title']}")
        print(f"Author: {result['author']}")
        print(f"Rating: {result['rating']}")
        print(f"Genre (AI): {result['genre']}")
        print(f"Summary (AI): {result['summary']}")
        print(f"Processing Time: {result['processing_time']:.2f}s")
    else:
        print(f"Processing Failed: {result['errors']}")
```

### Example 2: Batch Process with Statistics

```python
from processors.book_processor import BookProcessingEngine

urls = [
    'https://example.com/book1',
    'https://example.com/book2',
    'https://example.com/book3',
]

with BookProcessingEngine() as engine:
    report = engine.process_batch_with_report(urls)
    
    print(f"Total Books: {report['total_urls']}")
    print(f"Successful: {report['successful']}")
    print(f"Failed: {report['failed']}")
    print(f"Success Rate: {report['success_rate']:.1f}%")
    print(f"Average Time: {report['average_processing_time']:.2f}s")
    print(f"Total Time: {report['total_processing_time']:.2f}s")
    
    print("\nGenre Distribution:")
    for genre, count in sorted(
        report['genres_distribution'].items(),
        key=lambda x: x[1],
        reverse=True
    ):
        print(f"  {genre}: {count}")
```

### Example 3: Custom Configuration

```python
from processors.book_processor import BookProcessingEngine
from config_phase2 import SCRAPER_CONFIG, AI_ENGINE_CONFIG

# Customize settings
SCRAPER_CONFIG['browser'] = 'firefox'
SCRAPER_CONFIG['headless'] = True

AI_ENGINE_CONFIG['temperature'] = 0.5
AI_ENGINE_CONFIG['max_tokens'] = 256

engine = BookProcessingEngine(
    scraper_browser=SCRAPER_CONFIG['browser'],
    scraper_timeout=SCRAPER_CONFIG['wait_time'],
    headless=SCRAPER_CONFIG['headless'],
    lm_studio_url=AI_ENGINE_CONFIG['base_url'],
    ai_temperature=AI_ENGINE_CONFIG['temperature']
)

# Process books...
```

## Testing the Pipeline

### 1. Test LM Studio Connection

```bash
# Verify LM Studio is running
curl http://localhost:1234/v1/models

# Should return something like:
# {
#   "object": "list",
#   "data": [
#     {
#       "id": "local-model",
#       "object": "model",
#       "created": 1234567890,
#       "owned_by": "local"
#     }
#   ]
# }
```

### 2. Test Individual Components

```python
# Test Scraper
from scrapers.book_scraper import BookScraper

with BookScraper() as scraper:
    data = scraper.scrape_book('https://example.com/book')
    assert data['title']
    print("✓ Scraper working")

# Test AI
from ai_engine.ai_insights import AIInsights

ai = AIInsights()
if ai._validate_connection():
    description = "A thrilling mystery novel..."
    summary = ai.generate_summary(description)
    genre = ai.generate_genre(description)
    print(f"✓ AI working - Genre: {genre}")
```

### 3. Full Integration Test

```python
from processors.book_processor import BookProcessingEngine

with BookProcessingEngine() as engine:
    if engine.validate_connection():
        result = engine.process_book_url('https://example.com/book')
        
        if result['success'] and result['genre']:
            print("✓ Full pipeline working")
        else:
            print(f"✗ Pipeline error: {result['errors']}")
```

## Configuration

Edit `config_phase2.py` to customize:

```python
# Scraper settings
SCRAPER_CONFIG = {
    'browser': 'chrome',      # or 'firefox'
    'headless': True,
    'wait_time': 10,
}

# AI settings
AI_ENGINE_CONFIG = {
    'base_url': 'http://localhost:1234/v1',
    'temperature': 0.7,
    'max_tokens': 512,
}

# Processing
PROCESSOR_CONFIG = {
    'ai_processing': True,
    'batch_size': 5,
    'stop_on_error': False,
}
```

## Logging

All components log to console and file:

```
logs/book_processing.log
```

Set log level in component initialization:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Error Handling

All components include comprehensive error handling:

- Connection errors → Informative messages
- Scraping timeouts → Retry with backoff
- AI failures → Fallback to individual methods
- Invalid responses → Validation and defaults

## Performance Considerations

1. **Headless Mode**: Always use `headless=True` for servers
2. **Wait Times**: Adjust `wait_time` based on page load speed
3. **Temperature**: Lower for consistent results (summaries), higher for variety
4. **Max Tokens**: Lower to get faster responses, higher for detail
5. **Batch Processing**: Use for multiple books (more efficient)

## Next Steps (Phase 3)

- Integration with Django API endpoints
- Database storage of processed books
- Vector embedding generation
- ChromaDB/FAISS storage
- RAG pipeline implementation
- Chat endpoint

## Troubleshooting

### LM Studio Connection Error

```
Error: Cannot connect to LM Studio at http://localhost:1234
```

**Solution:**
1. Ensure LM Studio is running
2. Check it's listening on port 1234
3. Verify firewall allows localhost:1234
4. Try `curl http://localhost:1234/v1/models`

### Scraper Timeout

```
TimeoutException: Element not found after 10 seconds
```

**Solution:**
1. Increase `wait_time` parameter
2. Check if page has standard HTML structure
3. Try different browser (Firefox)
4. Disable JavaScript: `options.add_argument('--blink-settings=imagesEnabled=false')`

### AI Response Invalid

```
json.JSONDecodeError: LLM response not valid JSON
```

**Solution:**
1. Lower `temperature` for more structured responses
2. Reduce `max_tokens` for simpler responses
3. Check LM Studio model is loaded
4. Try different model in LM Studio

## References

- Selenium Documentation: https://www.selenium.dev/documentation/
- OpenAI Python Library: https://github.com/openai/openai-python
- LM Studio: https://lmstudio.ai/
- ChromaDB: https://docs.trychroma.com/
