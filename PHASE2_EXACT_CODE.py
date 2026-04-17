"""
PHASE 2: EXACT PYTHON CODE - Ready to Copy & Use

This file contains exact, copy-paste-ready Python code for Phase 2.
Just update the URLs and run!
"""

# ============================================================================
# EXAMPLE 1: SCRAPER ONLY
# ============================================================================

CODE_EXAMPLE_1 = """
from scrapers.book_scraper import BookScraper

# Single book
with BookScraper(browser='chrome', headless=True) as scraper:
    book = scraper.scrape_book('https://example.com/book')
    print(f"Title: {book['title']}")
    print(f"Author: {book['author']}")
    print(f"Description: {book['description'][:100]}...")
    print(f"Rating: {book['rating']}")

# Multiple books
urls = [
    'https://example.com/book1',
    'https://example.com/book2',
    'https://example.com/book3',
]

with BookScraper() as scraper:
    books = scraper.scrape_multiple_books(urls)
    for book in books:
        print(f"✓ {book['title']}")
"""


# ============================================================================
# EXAMPLE 2: AI INSIGHTS ONLY
# ============================================================================

CODE_EXAMPLE_2 = """
from ai_engine.ai_insights import AIInsights

ai = AIInsights(
    base_url='http://localhost:1234/v1',
    temperature=0.7,
    max_tokens=512
)

# Verify connection
if not ai._validate_connection():
    print("ERROR: LM Studio not running")
    exit(1)

description = '''
A gripping mystery novel where a detective uncovers a conspiracy
that reaches to the highest levels of government.
'''

# Generate summary
summary = ai.generate_summary(description)
print(f"Summary: {summary}")

# Generate genre
genre = ai.generate_genre(description)
print(f"Genre: {genre}")

# Generate both (more efficient)
insights = ai.generate_insights(description)
print(f"Summary: {insights['summary']}")
print(f"Genre: {insights['genre']}")

# Process complete book
result = ai.process_book_description("The Conspiracy", description)
print(f"Title: {result['title']}")
print(f"Genre: {result['genre']}")
"""


# ============================================================================
# EXAMPLE 3: COMPLETE PIPELINE - SINGLE BOOK
# ============================================================================

CODE_EXAMPLE_3 = """
from processors.book_processor import BookProcessingEngine

with BookProcessingEngine() as engine:
    # Validate connection
    if not engine.validate_connection():
        print("ERROR: LM Studio not running at http://localhost:1234")
        exit(1)
    
    # Process book
    url = 'https://www.example.com/book'
    result = engine.process_book_url(url)
    
    # Display results
    if result['success']:
        print("✓ Processing Complete")
        print(f"Title: {result['title']}")
        print(f"Author: {result['author']}")
        print(f"Rating: {result['rating']}")
        print(f"Genre: {result['genre']}")
        print(f"Summary: {result['summary']}")
        print(f"Time: {result['processing_time']:.2f}s")
    else:
        print(f"✗ Error: {result['errors']}")
"""


# ============================================================================
# EXAMPLE 4: BATCH PROCESSING
# ============================================================================

CODE_EXAMPLE_4 = """
from processors.book_processor import BookProcessingEngine

urls = [
    'https://example.com/book1',
    'https://example.com/book2',
    'https://example.com/book3',
]

with BookProcessingEngine() as engine:
    # Process all books with report
    report = engine.process_batch_with_report(urls)
    
    # Display summary
    print(f"Total Books: {report['total_urls']}")
    print(f"Successful: {report['successful']}")
    print(f"Failed: {report['failed']}")
    print(f"Success Rate: {report['success_rate']:.1f}%")
    print(f"Average Time: {report['average_processing_time']:.2f}s")
    print(f"Total Time: {report['total_processing_time']:.2f}s")
    
    # Genre distribution
    print("\\nGenre Distribution:")
    for genre, count in sorted(
        report['genres_distribution'].items(),
        key=lambda x: x[1],
        reverse=True
    ):
        print(f"  {genre}: {count}")
    
    # Display results
    print("\\nProcessed Books:")
    for result in report['results']:
        if result['success']:
            print(f"✓ {result['title']} ({result['genre']})")
        else:
            print(f"✗ {result['url']} - Error")
"""


# ============================================================================
# EXAMPLE 5: ERROR HANDLING
# ============================================================================

CODE_EXAMPLE_5 = """
from processors.book_processor import BookProcessingEngine

engine = BookProcessingEngine(
    scraper_timeout=20,      # Longer timeout
    headless=True,
    lm_studio_url='http://localhost:1234/v1'
)

try:
    # Validate connection first
    if not engine.validate_connection():
        print("LM Studio not running. Please start it first.")
        print("Download from: https://lmstudio.ai/")
        exit(1)
    
    # Process single URL
    result = engine.process_book_url('https://example.com/book')
    
    if result['success']:
        print(f"✓ Success: {result['title']}")
    else:
        print(f"✗ Failed: {result['errors']}")
        
except Exception as e:
    print(f"Error: {e}")

finally:
    engine.cleanup()
"""


# ============================================================================
# EXAMPLE 6: SAVE RESULTS TO FILE
# ============================================================================

CODE_EXAMPLE_6 = """
from processors.book_processor import BookProcessingEngine
import json
from datetime import datetime

urls = [
    'https://example.com/book1',
    'https://example.com/book2',
    'https://example.com/book3',
]

with BookProcessingEngine() as engine:
    # Process books
    report = engine.process_batch_with_report(urls)
    
    # Save to JSON
    filename = f"books_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"✓ Saved to {filename}")
    
    # Save successful books only
    successful_books = [r for r in report['results'] if r['success']]
    with open('successful_books.json', 'w') as f:
        json.dump(successful_books, f, indent=2)
    
    print(f"✓ Saved {len(successful_books)} successful books")
"""


# ============================================================================
# EXAMPLE 7: CUSTOM CONFIGURATION
# ============================================================================

CODE_EXAMPLE_7 = """
from processors.book_processor import BookProcessingEngine
from config_phase2 import SCRAPER_CONFIG, AI_ENGINE_CONFIG

# Modify configuration
SCRAPER_CONFIG['browser'] = 'firefox'
SCRAPER_CONFIG['wait_time'] = 15
SCRAPER_CONFIG['headless'] = True

AI_ENGINE_CONFIG['temperature'] = 0.5
AI_ENGINE_CONFIG['max_tokens'] = 256

# Create engine with custom config
engine = BookProcessingEngine(
    scraper_browser=SCRAPER_CONFIG['browser'],
    scraper_timeout=SCRAPER_CONFIG['wait_time'],
    headless=SCRAPER_CONFIG['headless'],
    lm_studio_url=AI_ENGINE_CONFIG['base_url'],
    ai_temperature=AI_ENGINE_CONFIG['temperature']
)

# Use engine
result = engine.process_book_url('https://example.com/book')

engine.cleanup()
"""


# ============================================================================
# EXAMPLE 8: INTEGRATION WITH DJANGO
# ============================================================================

CODE_EXAMPLE_8 = """
# In doc_intelligence/tasks.py or views.py

from processors.book_processor import BookProcessingEngine
from .models import Book

def process_book_from_url(url):
    '''Process a book URL and save to database'''
    
    with BookProcessingEngine() as engine:
        # Process
        result = engine.process_book_url(url)
        
        if result['success']:
            # Save to database
            book = Book.objects.create(
                title=result['title'],
                author=result['author'],
                description=result['description'],
                summary=result['summary'],
                genre=result['genre'],
                rating=float(result['rating']) if result['rating'] else None,
                reviews=int(result['reviews']) if result['reviews'] else 0,
                book_url=result['url']
            )
            return book
        else:
            raise Exception(f"Failed to process: {result['errors']}")

def process_multiple_from_urls(urls):
    '''Process multiple URLs and save to database'''
    
    with BookProcessingEngine() as engine:
        report = engine.process_batch_with_report(urls)
        
        books = []
        for result in report['results']:
            if result['success']:
                book = Book.objects.create(
                    title=result['title'],
                    author=result['author'],
                    description=result['description'],
                    summary=result['summary'],
                    genre=result['genre'],
                    rating=float(result['rating']) if result['rating'] else None,
                    reviews=int(result['reviews']) if result['reviews'] else 0,
                    book_url=result['url']
                )
                books.append(book)
        
        return books
"""


# ============================================================================
# EXAMPLE 9: COMPONENT TESTING
# ============================================================================

CODE_EXAMPLE_9 = """
from scrapers.book_scraper import BookScraper
from ai_engine.ai_insights import AIInsights
from processors.book_processor import BookProcessingEngine

def test_all_components():
    print("Testing Phase 2 Components...")
    
    # Test 1: Scraper
    print("\\n1. Testing BookScraper...")
    try:
        with BookScraper(headless=True) as scraper:
            print("   ✓ BookScraper initialized")
        print("   ✓ BookScraper working")
    except Exception as e:
        print(f"   ✗ BookScraper error: {e}")
    
    # Test 2: AI Insights
    print("\\n2. Testing AIInsights...")
    try:
        ai = AIInsights()
        if ai._validate_connection():
            print("   ✓ LM Studio connection successful")
            
            test_desc = "A mystery novel about a detective."
            summary = ai.generate_summary(test_desc)
            genre = ai.generate_genre(test_desc)
            
            if summary and genre:
                print("   ✓ AI processing working")
                print(f"     Genre: {genre}")
            else:
                print("   ✗ AI processing failed")
        else:
            print("   ✗ LM Studio not running")
    except Exception as e:
        print(f"   ✗ AIInsights error: {e}")
    
    # Test 3: Engine
    print("\\n3. Testing BookProcessingEngine...")
    try:
        with BookProcessingEngine() as engine:
            if engine.validate_connection():
                print("   ✓ BookProcessingEngine initialized")
                print("   ✓ All components working!")
            else:
                print("   ✗ Connection failed")
    except Exception as e:
        print(f"   ✗ Engine error: {e}")

if __name__ == '__main__':
    test_all_components()
"""


# ============================================================================
# EXAMPLE 10: REAL-WORLD WORKFLOW
# ============================================================================

CODE_EXAMPLE_10 = """
from processors.book_processor import BookProcessingEngine
import json
import logging
from datetime import datetime

# Setup logging
logging.basicConfig(level=logging.INFO)

def build_book_database(book_urls, output_file='books.json'):
    '''
    Real-world workflow: Process books and build database
    '''
    
    print(f"Starting book processing for {len(book_urls)} URLs...")
    
    # Initialize engine
    with BookProcessingEngine() as engine:
        # Step 1: Validate
        if not engine.validate_connection():
            print("ERROR: LM Studio not running")
            return None
        
        print("✓ LM Studio connected")
        
        # Step 2: Process all books
        print(f"Processing {len(book_urls)} books...")
        report = engine.process_batch_with_report(book_urls)
        
        # Step 3: Display summary
        print(f"\\n✓ Completed: {report['successful']}/{report['total_urls']}")
        print(f"  Success Rate: {report['success_rate']:.1f}%")
        print(f"  Total Time: {report['total_processing_time']:.2f}s")
        
        # Step 4: Show genre distribution
        print("\\nGenre Distribution:")
        for genre, count in sorted(
            report['genres_distribution'].items(),
            key=lambda x: x[1],
            reverse=True
        ):
            print(f"  {genre}: {count}")
        
        # Step 5: Save results
        with open(output_file, 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        print(f"\\n✓ Saved to {output_file}")
        
        # Step 6: Return successful books
        books = [r for r in report['results'] if r['success']]
        return {
            'count': len(books),
            'books': books,
            'report': report
        }

# Usage
if __name__ == '__main__':
    urls = [
        'https://example.com/book1',
        'https://example.com/book2',
        'https://example.com/book3',
    ]
    
    result = build_book_database(urls)
    if result:
        print(f"\\n✓ Successfully processed {result['count']} books")
"""


# ============================================================================
# INSTALLATION & SETUP
# ============================================================================

SETUP_GUIDE = """
PHASE 2: SETUP INSTRUCTIONS

1. Install LM Studio
   - Download: https://lmstudio.ai/
   - Install on your computer
   - Download a model (e.g., Mistral 7B, Neural-Chat-7B)
   - Start the server

2. Verify LM Studio is running
   curl http://localhost:1234/v1/models

3. Install OpenAI library
   pip install openai>=1.0.0

4. Test imports
   python -c "from scrapers.book_scraper import BookScraper; print('✓')"
   python -c "from ai_engine.ai_insights import AIInsights; print('✓')"
   python -c "from processors.book_processor import BookProcessingEngine; print('✓')"

5. Run examples
   python example_phase2.py

6. Ready to use!
   Copy code examples from this file and adapt with real URLs
"""


# ============================================================================
# MAIN: PRINT ALL EXAMPLES
# ============================================================================

if __name__ == '__main__':
    print("\n" + "=" * 80)
    print("PHASE 2: EXACT PYTHON CODE - READY TO COPY & USE")
    print("=" * 80)
    
    examples = [
        ("1. Scraper Only", CODE_EXAMPLE_1),
        ("2. AI Insights Only", CODE_EXAMPLE_2),
        ("3. Complete Pipeline - Single Book", CODE_EXAMPLE_3),
        ("4. Batch Processing", CODE_EXAMPLE_4),
        ("5. Error Handling", CODE_EXAMPLE_5),
        ("6. Save Results to File", CODE_EXAMPLE_6),
        ("7. Custom Configuration", CODE_EXAMPLE_7),
        ("8. Integration with Django", CODE_EXAMPLE_8),
        ("9. Component Testing", CODE_EXAMPLE_9),
        ("10. Real-World Workflow", CODE_EXAMPLE_10),
    ]
    
    for title, code in examples:
        print(f"\n{'=' * 80}")
        print(f"  {title}")
        print("=" * 80)
        print(code)
    
    print(f"\n{'=' * 80}")
    print("SETUP INSTRUCTIONS")
    print("=" * 80)
    print(SETUP_GUIDE)
    
    print(f"\n{'=' * 80}")
    print("READY TO USE!")
    print("=" * 80)
    print("\nNext steps:")
    print("1. Copy any example code above")
    print("2. Replace URLs with real book websites")
    print("3. Run the code")
    print("4. See results!")
    print("\nFor detailed documentation, see:")
    print("  - PHASE2.md")
    print("  - PHASE2_QUICKSTART.md")
    print("  - PHASE2_SUMMARY.md")
    print("=" * 80 + "\n")
