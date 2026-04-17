"""
Book Processing Engine

Main service that orchestrates the complete book processing pipeline:
1. Scrape book information from URL
2. Generate AI insights (summary and genre)
3. Return enriched book data

This module ties together the web scraper and AI insights generator.

Usage:
    processor = BookProcessingEngine()
    result = processor.process_book_url("https://example.com/book")
    
    # Or process multiple books
    results = processor.process_multiple_urls([url1, url2, url3])
"""

import logging
from typing import Dict, List, Optional, Any
from datetime import datetime
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from scrapers.book_scraper import BookScraper
from ai_engine.ai_insights import AIInsights

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class BookProcessingEngine:
    """
    Complete book processing pipeline combining scraping and AI insights.
    
    Attributes:
        scraper: BookScraper instance
        ai_insights: AIInsights instance
        timeout: Scraping timeout (seconds)
    """
    
    def __init__(
        self,
        scraper_browser: str = 'chrome',
        scraper_timeout: int = 10,
        headless: bool = True,
        lm_studio_url: str = 'http://localhost:1234/v1',
        ai_temperature: float = 0.7
    ):
        """
        Initialize the BookProcessingEngine.
        
        Args:
            scraper_browser: Browser for scraper ('chrome' or 'firefox')
            scraper_timeout: Timeout for web scraping (seconds)
            headless: Run browser in headless mode
            lm_studio_url: LM Studio API endpoint
            ai_temperature: Model temperature for AI insights
        """
        self.scraper = BookScraper(
            browser=scraper_browser,
            wait_time=scraper_timeout,
            headless=headless
        )
        
        self.ai_insights = AIInsights(
            base_url=lm_studio_url,
            temperature=ai_temperature
        )
        
        self.lm_studio_url = lm_studio_url
        logger.info("BookProcessingEngine initialized")
    
    def validate_connection(self) -> bool:
        """
        Validate connection to LM Studio.
        
        Returns:
            True if connection successful
        """
        logger.info("Validating LM Studio connection...")
        return self.ai_insights._validate_connection()
    
    def process_book_url(
        self,
        url: str,
        ai_processing: bool = True
    ) -> Dict[str, Any]:
        """
        Process a single book URL: scrape and generate AI insights.
        
        Args:
            url: Book webpage URL
            ai_processing: If True, generate summary and genre. Default: True
            
        Returns:
            Dictionary with scraped data and AI insights:
            {
                'success': bool,
                'url': str,
                'title': str,
                'author': str,
                'description': str,
                'rating': Optional[str],
                'reviews': Optional[str],
                'summary': Optional[str],  # AI-generated
                'genre': Optional[str],     # AI-generated
                'processing_time': float,
                'errors': List[str]
            }
        """
        import time
        start_time = time.time()
        errors = []
        
        logger.info(f"Starting book processing for: {url}")
        
        try:
            # Step 1: Scrape book data
            logger.info("Step 1: Scraping book data...")
            book_data = self.scraper.scrape_book(url)
            
            result = {
                'success': True,
                'url': url,
                'title': book_data.get('title'),
                'author': book_data.get('author'),
                'description': book_data.get('description'),
                'rating': book_data.get('rating'),
                'reviews': book_data.get('reviews'),
                'summary': None,
                'genre': None,
                'processed_at': datetime.now().isoformat(),
                'processing_time': 0.0,
                'errors': []
            }
            
            # Step 2: Generate AI insights
            if ai_processing:
                try:
                    logger.info("Step 2: Generating AI insights...")
                    insights = self.ai_insights.generate_insights(
                        book_data.get('description', '')
                    )
                    
                    result['summary'] = insights.get('summary')
                    result['genre'] = insights.get('genre', 'Other')
                    logger.info(f"AI insights generated - Genre: {result['genre']}")
                
                except Exception as ai_error:
                    error_msg = f"AI processing error: {str(ai_error)}"
                    logger.warning(error_msg)
                    errors.append(error_msg)
                    result['errors'] = errors
            
            result['processing_time'] = time.time() - start_time
            logger.info(f"Book processing complete in {result['processing_time']:.2f}s")
            return result
        
        except Exception as e:
            error_msg = f"Scraping error: {str(e)}"
            logger.error(error_msg)
            
            return {
                'success': False,
                'url': url,
                'title': None,
                'author': None,
                'description': None,
                'rating': None,
                'reviews': None,
                'summary': None,
                'genre': None,
                'processed_at': datetime.now().isoformat(),
                'processing_time': time.time() - start_time,
                'errors': [error_msg]
            }
    
    def process_multiple_urls(
        self,
        urls: List[str],
        ai_processing: bool = True,
        stop_on_error: bool = False
    ) -> List[Dict[str, Any]]:
        """
        Process multiple book URLs.
        
        Args:
            urls: List of book URLs
            ai_processing: If True, generate AI insights for each book
            stop_on_error: If True, stop on first error. Default: False
            
        Returns:
            List of processed book data dictionaries
        """
        results = []
        
        for idx, url in enumerate(urls, 1):
            try:
                logger.info(f"Processing book {idx}/{len(urls)}: {url}")
                result = self.process_book_url(url, ai_processing)
                results.append(result)
            
            except Exception as e:
                error_msg = f"Failed to process {url}: {str(e)}"
                logger.error(error_msg)
                
                if stop_on_error:
                    raise
                
                results.append({
                    'success': False,
                    'url': url,
                    'errors': [error_msg]
                })
        
        successful = sum(1 for r in results if r.get('success', False))
        logger.info(f"Processing complete: {successful}/{len(urls)} books processed successfully")
        
        return results
    
    def process_batch_with_report(
        self,
        urls: List[str],
        ai_processing: bool = True
    ) -> Dict[str, Any]:
        """
        Process a batch of URLs and generate a summary report.
        
        Args:
            urls: List of book URLs
            ai_processing: Generate AI insights
            
        Returns:
            Dictionary with results and summary statistics
        """
        import time
        start_time = time.time()
        
        logger.info(f"Starting batch processing of {len(urls)} books...")
        results = self.process_multiple_urls(urls, ai_processing)
        
        # Calculate statistics
        successful = sum(1 for r in results if r.get('success', False))
        failed = len(urls) - successful
        
        genres = {}
        for result in results:
            if result.get('genre'):
                genre = result['genre']
                genres[genre] = genres.get(genre, 0) + 1
        
        avg_processing_time = sum(
            r.get('processing_time', 0) for r in results
        ) / len(results) if results else 0
        
        report = {
            'total_urls': len(urls),
            'successful': successful,
            'failed': failed,
            'success_rate': (successful / len(urls) * 100) if urls else 0,
            'genres_distribution': genres,
            'average_processing_time': avg_processing_time,
            'total_processing_time': time.time() - start_time,
            'results': results
        }
        
        logger.info(f"Batch processing complete - Success rate: {report['success_rate']:.1f}%")
        return report
    
    def cleanup(self):
        """Close all resources."""
        logger.info("Cleaning up resources...")
        try:
            self.scraper.close()
        except Exception as e:
            logger.warning(f"Error closing scraper: {e}")
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.cleanup()


# Example usage and testing
if __name__ == '__main__':
    print("=" * 80)
    print("BOOK PROCESSING ENGINE - DEMO")
    print("=" * 80)
    
    # Initialize engine
    print("\nInitializing BookProcessingEngine...")
    engine = BookProcessingEngine(
        scraper_browser='chrome',
        scraper_timeout=10,
        headless=True,
        lm_studio_url='http://localhost:1234/v1',
        ai_temperature=0.7
    )
    
    try:
        # Validate LM Studio connection
        print("\n1. Validating LM Studio connection...")
        if not engine.validate_connection():
            print("ERROR: Cannot connect to LM Studio!")
            print("Make sure LM Studio is running at http://localhost:1234")
            exit(1)
        print("✓ LM Studio connection successful")
        
        # Example 1: Process a single URL
        print("\n2. Processing a single book URL...")
        print("(Using example URL - replace with actual book URL)")
        
        # Simulated result for demonstration
        example_url = 'https://example.com/book'
        print(f"\nURL: {example_url}")
        print("\nNote: To test with a real book:")
        print("- Replace the URL with an actual book website")
        print("- Ensure the site has standard HTML elements:")
        print("  • <h1> for title")
        print("  • <span> or <div> with class 'author'")
        print("  • <div> or <article> with description")
        
        # Example 2: Process multiple URLs
        print("\n3. Processing multiple books (batch mode)...")
        print("Example code:")
        print("""
urls = [
    'https://example.com/book1',
    'https://example.com/book2',
    'https://example.com/book3'
]

results = engine.process_multiple_urls(urls, ai_processing=True)

for result in results:
    if result['success']:
        print(f"Title: {result['title']}")
        print(f"Genre: {result['genre']}")
        print(f"Summary: {result['summary']}")
        """
        
        # Example 3: Using context manager
        print("\n4. Using context manager (recommended)...")
        print("""
with BookProcessingEngine() as engine:
    result = engine.process_book_url('https://example.com/book')
    # Resources automatically cleaned up
        """
        
    finally:
        engine.cleanup()
    
    print("\n" + "=" * 80)
    print("Ready to process books! See code comments for usage examples.")
    print("=" * 80)
