"""
Book Web Scraper using Selenium

This module provides a flexible web scraper for extracting book information
from generic webpages. It handles various HTML structures and provides
robust error handling.

Usage:
    scraper = BookScraper()
    book_data = scraper.scrape_book("https://example.com/book")
"""

import logging
from typing import Dict, Optional, List
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    WebDriverException
)
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BookScraper:
    """
    A flexible book scraper that extracts book information from webpages.
    
    Supports multiple HTML structures and browsers (Chrome, Firefox).
    Includes error handling, logging, and retry mechanisms.
    
    Attributes:
        browser: 'chrome' or 'firefox'
        wait_time: Maximum wait time for element loading (seconds)
    """
    
    # Common CSS selectors and XPath patterns for book elements
    TITLE_SELECTORS = [
        'h1.book-title',
        'h1[class*="title"]',
        'h2.book-title',
        'span.book-title',
        'div.book-header h1',
        'article h1',
        'h1',
    ]
    
    AUTHOR_SELECTORS = [
        'span.author',
        'div.author',
        'a.author-link',
        'span[class*="author"]',
        'div[class*="author"]',
        'p.author',
    ]
    
    DESCRIPTION_SELECTORS = [
        'div.description',
        'div.book-description',
        'div[class*="description"]',
        'p.synopsis',
        'div.synopsis',
        'article p',
        'div[class*="synopsis"]',
    ]
    
    RATING_SELECTORS = [
        'span.rating',
        'div.rating',
        'span[class*="rating"]',
        'div[class*="rating"]',
    ]
    
    REVIEW_COUNT_SELECTORS = [
        'span.review-count',
        'span[class*="review"]',
        'div[class*="review"]',
    ]
    
    def __init__(
        self,
        browser: str = 'chrome',
        wait_time: int = 10,
        headless: bool = True
    ):
        """
        Initialize the BookScraper.
        
        Args:
            browser: Browser to use ('chrome' or 'firefox'). Default: 'chrome'
            wait_time: Maximum seconds to wait for elements to load. Default: 10
            headless: Run browser in headless mode. Default: True
        """
        self.browser_type = browser.lower()
        self.wait_time = wait_time
        self.headless = headless
        self.driver = None
    
    def _init_driver(self):
        """Initialize WebDriver with specified browser."""
        try:
            if self.browser_type == 'chrome':
                options = ChromeOptions()
                if self.headless:
                    options.add_argument('--headless')
                options.add_argument('--no-sandbox')
                options.add_argument('--disable-dev-shm-usage')
                options.add_argument('--disable-blink-features=AutomationControlled')
                options.add_experimental_option('excludeSwitches', ['enable-automation'])
                options.add_experimental_option('useAutomationExtension', False)
                
                self.driver = webdriver.Chrome(options=options)
                logger.info("Chrome WebDriver initialized")
            
            elif self.browser_type == 'firefox':
                options = FirefoxOptions()
                if self.headless:
                    options.add_argument('--headless')
                options.add_argument('--no-sandbox')
                
                self.driver = webdriver.Firefox(options=options)
                logger.info("Firefox WebDriver initialized")
            
            else:
                raise ValueError(f"Unsupported browser: {self.browser_type}")
        
        except WebDriverException as e:
            logger.error(f"Failed to initialize WebDriver: {e}")
            raise
    
    def _find_element_by_selectors(
        self,
        selectors: List[str],
        timeout: Optional[int] = None
    ) -> Optional[str]:
        """
        Try multiple selectors to find and extract text from an element.
        
        Args:
            selectors: List of CSS selectors to try
            timeout: Optional timeout for waiting
            
        Returns:
            Extracted text or None if not found
        """
        if timeout is None:
            timeout = self.wait_time
        
        wait = WebDriverWait(self.driver, timeout)
        
        for selector in selectors:
            try:
                # Try CSS selector first
                element = wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                )
                text = element.text.strip()
                if text:
                    logger.info(f"Found element using selector: {selector}")
                    return text
            
            except TimeoutException:
                logger.debug(f"Selector not found: {selector}")
                continue
            except NoSuchElementException:
                logger.debug(f"Element not found for selector: {selector}")
                continue
        
        logger.warning(f"No element found among {len(selectors)} selectors")
        return None
    
    def scrape_book(self, url: str) -> Dict[str, Optional[str]]:
        """
        Scrape book information from the given URL.
        
        Args:
            url: URL of the book webpage
            
        Returns:
            Dictionary with keys: title, author, description, rating, reviews, url
            
        Raises:
            WebDriverException: If browser fails to load or navigate
            TimeoutException: If elements take too long to load
        """
        if self.driver is None:
            self._init_driver()
        
        try:
            logger.info(f"Scraping URL: {url}")
            self.driver.get(url)
            
            # Wait for page to load
            self.driver.implicitly_wait(3)
            
            # Extract book information
            title = self._find_element_by_selectors(self.TITLE_SELECTORS)
            author = self._find_element_by_selectors(self.AUTHOR_SELECTORS)
            description = self._find_element_by_selectors(self.DESCRIPTION_SELECTORS, timeout=15)
            rating = self._find_element_by_selectors(self.RATING_SELECTORS)
            reviews = self._find_element_by_selectors(self.REVIEW_COUNT_SELECTORS)
            
            # Clean up data
            book_data = {
                'title': title or 'Unknown Title',
                'author': author or 'Unknown Author',
                'description': description or 'No description available',
                'rating': rating,
                'reviews': reviews,
                'url': url
            }
            
            logger.info(f"Successfully scraped book: {book_data['title']}")
            return book_data
        
        except TimeoutException as e:
            logger.error(f"Timeout while scraping {url}: {e}")
            raise
        
        except WebDriverException as e:
            logger.error(f"WebDriver error while scraping {url}: {e}")
            raise
        
        except Exception as e:
            logger.error(f"Unexpected error while scraping {url}: {e}")
            raise
    
    def scrape_multiple_books(
        self,
        urls: List[str],
        stop_on_error: bool = False
    ) -> List[Dict[str, Optional[str]]]:
        """
        Scrape multiple book URLs.
        
        Args:
            urls: List of book URLs
            stop_on_error: If True, stop on first error. If False, skip errors.
            
        Returns:
            List of book data dictionaries
        """
        books = []
        
        for url in urls:
            try:
                book = self.scrape_book(url)
                books.append(book)
            
            except Exception as e:
                logger.error(f"Failed to scrape {url}: {e}")
                if stop_on_error:
                    raise
                continue
        
        logger.info(f"Successfully scraped {len(books)} out of {len(urls)} books")
        return books
    
    def close(self):
        """Close the WebDriver and cleanup resources."""
        if self.driver:
            self.driver.quit()
            logger.info("WebDriver closed")
    
    def __enter__(self):
        """Context manager entry."""
        if self.driver is None:
            self._init_driver()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()


# Example usage
if __name__ == '__main__':
    # Example: Scrape a single book
    scraper = BookScraper(browser='chrome', headless=True)
    
    try:
        # Note: Replace with actual book URL
        book_data = scraper.scrape_book('https://example.com/book')
        print("Scraped Data:")
        print(book_data)
    
    finally:
        scraper.close()
    
    # Alternative: Using context manager
    with BookScraper(browser='chrome', headless=True) as scraper:
        book_data = scraper.scrape_book('https://example.com/book')
        print(book_data)
