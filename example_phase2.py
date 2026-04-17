"""
Phase 2 Complete Example - Standalone Demo

This file demonstrates the complete book processing pipeline:
1. Scraping book information with Selenium
2. Generating AI insights using LM Studio

Usage:
    python example_phase2.py

Requirements:
    - LM Studio running at http://localhost:1234
    - Chrome or Firefox browser installed
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from scrapers.book_scraper import BookScraper
from ai_engine.ai_insights import AIInsights
from processors.book_processor import BookProcessingEngine
import time


def print_header(title: str):
    """Print a formatted header."""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80 + "\n")


def example_1_test_scraper():
    """Example 1: Test the BookScraper component."""
    print_header("Example 1: BookScraper Component Test")
    
    print("This example demonstrates how to use the BookScraper to extract")
    print("book information from a webpage.\n")
    
    print("Code:")
    print("""
    from scrapers.book_scraper import BookScraper
    
    with BookScraper(browser='chrome', headless=True) as scraper:
        book = scraper.scrape_book('https://example.com/book')
        
        print(f"Title: {book['title']}")
        print(f"Author: {book['author']}")
        print(f"Description: {book['description']}")
    """)
    
    print("\nExpected Output:")
    print("""
    {
        'title': 'The Great Gatsby',
        'author': 'F. Scott Fitzgerald',
        'description': 'A novel set in Jazz Age...',
        'rating': '4.2',
        'reviews': '123456',
        'url': 'https://example.com/book'
    }
    """)
    
    print("\nKey Features:")
    print("✓ Multi-browser support (Chrome, Firefox)")
    print("✓ Flexible HTML selector matching")
    print("✓ Automatic WebDriver handling")
    print("✓ Headless mode for servers")
    print("✓ Context manager support")
    print("✓ Error handling with retries")


def example_2_test_ai_insights():
    """Example 2: Test the AIInsights component."""
    print_header("Example 2: AIInsights Component Test")
    
    print("This example demonstrates how to generate AI insights")
    print("(summary + genre) using LM Studio.\n")
    
    print("Code:")
    print("""
    from ai_engine.ai_insights import AIInsights
    
    ai = AIInsights(base_url='http://localhost:1234/v1')
    
    if ai._validate_connection():
        description = "A gripping thriller about a detective..."
        
        # Generate summary
        summary = ai.generate_summary(description)
        print(f"Summary: {summary}")
        
        # Generate genre
        genre = ai.generate_genre(description)
        print(f"Genre: {genre}")
        
        # Or both at once (more efficient)
        insights = ai.generate_insights(description)
        print(f"Genre: {insights['genre']}")
    """)
    
    print("\nExpected Output:")
    print("""
    Summary: A suspenseful detective novel that explores themes of
    justice, corruption, and personal vengeance...
    
    Genre: Thriller
    """)
    
    print("\nKey Features:")
    print("✓ OpenAI-compatible API (works with LM Studio)")
    print("✓ Separate methods: generate_summary(), generate_genre()")
    print("✓ Combined method for efficiency: generate_insights()")
    print("✓ Configurable temperature for creativity")
    print("✓ Automatic JSON parsing and fallback")
    print("✓ Connection validation")


def example_3_full_pipeline():
    """Example 3: Test the complete processing pipeline."""
    print_header("Example 3: Complete BookProcessingEngine")
    
    print("This example shows the full pipeline: scrape + AI processing.\n")
    
    print("Code:")
    print("""
    from processors.book_processor import BookProcessingEngine
    
    with BookProcessingEngine() as engine:
        # Validate connection first
        if not engine.validate_connection():
            print("LM Studio not running")
            exit(1)
        
        # Process a single book
        result = engine.process_book_url('https://example.com/book')
        
        if result['success']:
            print(f"Title: {result['title']}")
            print(f"Genre: {result['genre']}")
            print(f"Summary: {result['summary']}")
            print(f"Time: {result['processing_time']:.2f}s")
        else:
            print(f"Error: {result['errors']}")
    """)
    
    print("\nExpected Output:")
    print("""
    Title: The Mystery of the Hidden Library
    Genre: Mystery
    Summary: A gripping mystery novel where a young librarian
    discovers an ancient library...
    Time: 15.32s
    """)
    
    print("\nOutput Dictionary:")
    print("""
    {
        'success': True,
        'url': 'https://example.com/book',
        'title': 'Book Title',
        'author': 'Author Name',
        'description': 'Full description...',
        'rating': '4.5',
        'reviews': '1000',
        'summary': 'AI-generated summary...',  # Generated by LM Studio
        'genre': 'Genre Name',                 # Classified by LM Studio
        'processed_at': '2024-04-17T...',
        'processing_time': 15.32,
        'errors': []
    }
    """)


def example_4_batch_processing():
    """Example 4: Batch processing multiple books."""
    print_header("Example 4: Batch Processing")
    
    print("Process multiple books efficiently with statistics.\n")
    
    print("Code:")
    print("""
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
        print(f"Average Time: {report['average_processing_time']:.2f}s")
        
        print("\\nGenre Distribution:")
        for genre, count in report['genres_distribution'].items():
            print(f"  {genre}: {count}")
    """)
    
    print("\nExpected Output:")
    print("""
    Processed: 3/3
    Success Rate: 100.0%
    Average Time: 14.52s
    
    Genre Distribution:
      Thriller: 1
      Science Fiction: 1
      Mystery: 1
    """)
    
    print("\nReport Dictionary:")
    print("""
    {
        'total_urls': 3,
        'successful': 3,
        'failed': 0,
        'success_rate': 100.0,
        'genres_distribution': {
            'Thriller': 1,
            'Science Fiction': 1,
            'Mystery': 1
        },
        'average_processing_time': 14.52,
        'total_processing_time': 43.56,
        'results': [result1, result2, result3]
    }
    """)


def example_5_error_handling():
    """Example 5: Error handling and edge cases."""
    print_header("Example 5: Error Handling")
    
    print("Robust error handling for various scenarios.\n")
    
    print("1. LM Studio Not Running:")
    print("""
    if not engine.validate_connection():
        print("LM Studio not running at http://localhost:1234")
        # Start LM Studio before proceeding
    """)
    
    print("\n2. Invalid URL:")
    print("""
    result = engine.process_book_url('invalid-url')
    if not result['success']:
        print(f"Error: {result['errors']}")
    """)
    
    print("\n3. Page Load Timeout:")
    print("""
    engine = BookProcessingEngine(scraper_timeout=30)  # Longer timeout
    result = engine.process_book_url(url)
    """)
    
    print("\n4. Batch with Error Recovery:")
    print("""
    results = engine.process_multiple_urls(urls, stop_on_error=False)
    # Continues processing even if some fail
    
    for result in results:
        if not result['success']:
            print(f"Failed: {result['url']} - {result['errors']}")
    """)


def example_6_configuration():
    """Example 6: Custom configuration."""
    print_header("Example 6: Configuration")
    
    print("Customize scraper and AI settings.\n")
    
    print("Code:")
    print("""
    from processors.book_processor import BookProcessingEngine
    from config_phase2 import SCRAPER_CONFIG, AI_ENGINE_CONFIG
    
    # Customize configuration
    SCRAPER_CONFIG['browser'] = 'firefox'
    SCRAPER_CONFIG['wait_time'] = 20
    
    AI_ENGINE_CONFIG['temperature'] = 0.5
    AI_ENGINE_CONFIG['max_tokens'] = 256
    
    # Create engine with custom config
    engine = BookProcessingEngine(
        scraper_browser=SCRAPER_CONFIG['browser'],
        scraper_timeout=SCRAPER_CONFIG['wait_time'],
        ai_temperature=AI_ENGINE_CONFIG['temperature']
    )
    """)
    
    print("\nConfiguration Options:")
    print("""
    SCRAPER_CONFIG:
      - browser: 'chrome' or 'firefox'
      - headless: True/False
      - wait_time: seconds
    
    AI_ENGINE_CONFIG:
      - base_url: LM Studio endpoint
      - temperature: 0.0 (deterministic) to 1.0 (creative)
      - max_tokens: response length limit
    
    PROCESSOR_CONFIG:
      - ai_processing: True/False
      - batch_size: process N books at once
      - stop_on_error: True/False
    """)


def example_7_real_world_scenario():
    """Example 7: Real-world usage scenario."""
    print_header("Example 7: Real-World Scenario")
    
    print("Complete workflow for building a book database.\n")
    
    print("Scenario: Scrape 10 books from a bookstore site and")
    print("          classify them with AI.\n")
    
    print("Code:")
    print("""
    from processors.book_processor import BookProcessingEngine
    import json
    
    # Step 1: Collect book URLs
    book_urls = [
        'https://bookstore.com/book1',
        'https://bookstore.com/book2',
        # ... 10 URLs
    ]
    
    # Step 2: Initialize engine
    with BookProcessingEngine() as engine:
        # Step 3: Validate connection
        if not engine.validate_connection():
            print("ERROR: LM Studio not ready")
            exit(1)
        
        # Step 4: Process all books
        report = engine.process_batch_with_report(book_urls)
        
        # Step 5: Save results
        with open('processed_books.json', 'w') as f:
            json.dump(report, f, indent=2)
        
        # Step 6: Display summary
        print(f"Processed: {report['successful']}/{report['total_urls']}")
        print(f"Success Rate: {report['success_rate']:.1f}%")
        print(f"Total Time: {report['total_processing_time']:.2f}s")
        
        # Step 7: Analyze genres
        print("\\nGenre Breakdown:")
        for genre, count in sorted(
            report['genres_distribution'].items(),
            key=lambda x: x[1],
            reverse=True
        ):
            percentage = (count / report['successful'] * 100)
            print(f"  {genre}: {count} ({percentage:.1f}%)")
        
        # Step 8: Store in database (Phase 3)
        for result in report['results']:
            if result['success']:
                # Save to Django model
                # Book.objects.create(
                #     title=result['title'],
                #     author=result['author'],
                #     description=result['description'],
                #     summary=result['summary'],
                #     genre=result['genre'],
                #     rating=result['rating'],
                #     book_url=result['url']
                # )
                pass
    """)


def main():
    """Run all examples."""
    print("\n")
    print("╔" + "═" * 78 + "╗")
    print("║" + " PHASE 2: SCRAPER & AI INSIGHTS - COMPLETE EXAMPLES ".center(78) + "║")
    print("╚" + "═" * 78 + "╝")
    
    print("\nThis document provides comprehensive examples of Phase 2 components:\n")
    print("  1. BookScraper - Web scraping with Selenium")
    print("  2. AIInsights - AI processing with LM Studio")
    print("  3. BookProcessingEngine - Complete pipeline")
    print("  4. Batch Processing - Process multiple books")
    print("  5. Error Handling - Robust error management")
    print("  6. Configuration - Customize components")
    print("  7. Real-World Scenario - Complete workflow")
    
    # Run examples
    example_1_test_scraper()
    example_2_test_ai_insights()
    example_3_full_pipeline()
    example_4_batch_processing()
    example_5_error_handling()
    example_6_configuration()
    example_7_real_world_scenario()
    
    # Setup instructions
    print_header("Setup Instructions")
    
    print("1. Start LM Studio:")
    print("   - Download from https://lmstudio.ai/")
    print("   - Download a model (Mistral 7B, Neural-Chat, etc.)")
    print("   - Start the server (port 1234)")
    print("   - Verify: curl http://localhost:1234/v1/models")
    
    print("\n2. Install OpenAI library:")
    print("   - pip install openai>=1.0.0")
    
    print("\n3. Verify imports:")
    print("   - python -c \"from scrapers.book_scraper import BookScraper\"")
    print("   - python -c \"from ai_engine.ai_insights import AIInsights\"")
    print("   - python -c \"from processors.book_processor import BookProcessingEngine\"")
    
    print("\n4. Run examples:")
    print("   - See code snippets in each example above")
    print("   - Modify with real URLs")
    print("   - Run in Python REPL or script")
    
    # Next steps
    print_header("Next Steps")
    
    print("Phase 3 - Vector Embeddings & RAG:")
    print("  ✓ Generate embeddings for book descriptions")
    print("  ✓ Store in ChromaDB/FAISS")
    print("  ✓ Implement similarity search")
    print("  ✓ Build RAG pipeline for Q&A")
    print("  ✓ Create chat endpoint")
    
    print("\nIntegration:")
    print("  ✓ Connect to Django API endpoints")
    print("  ✓ Store processed books in MySQL")
    print("  ✓ Build React/Next.js frontend")
    
    print("\n" + "=" * 80)
    print("For detailed documentation, see: PHASE2.md")
    print("For quick reference, see: PHASE2_QUICKSTART.md")
    print("=" * 80 + "\n")


if __name__ == '__main__':
    main()
