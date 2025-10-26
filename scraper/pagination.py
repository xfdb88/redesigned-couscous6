"""
Pagination Handler Module
Support for multi-page scraping
"""

from typing import List, Optional, Callable
from .web_scraper import WebScraper
from .parser import DataParser
import logging


class PaginationHandler:
    """
    Handler for scraping multiple pages with pagination support
    """
    
    def __init__(self, scraper: WebScraper, parser: DataParser):
        """
        Initialize pagination handler
        
        Args:
            scraper: WebScraper instance
            parser: DataParser instance
        """
        self.scraper = scraper
        self.parser = parser
        self.logger = logging.getLogger(__name__)
    
    def scrape_pages(self, start_url: str, max_pages: int = 10, 
                     page_pattern: Optional[str] = None,
                     next_page_extractor: Optional[Callable] = None) -> List[dict]:
        """
        Scrape multiple pages starting from start_url
        
        Args:
            start_url: Starting URL
            max_pages: Maximum number of pages to scrape
            page_pattern: URL pattern for pagination (e.g., 'https://example.com/page/{}')
            next_page_extractor: Custom function to extract next page URL from current page data
            
        Returns:
            List of parsed data from all pages
        """
        all_data = []
        current_url = start_url
        pages_scraped = 0
        
        while current_url and pages_scraped < max_pages:
            self.logger.info(f"Scraping page {pages_scraped + 1}/{max_pages}: {current_url}")
            
            # Fetch page
            html = self.scraper.fetch(current_url)
            if not html:
                self.logger.warning(f"Failed to fetch page: {current_url}")
                break
            
            # Parse page
            parsed_data = self.parser.parse(html, current_url)
            all_data.append(parsed_data)
            
            pages_scraped += 1
            
            # Find next page
            if page_pattern:
                # Use pattern-based pagination
                current_url = page_pattern.format(pages_scraped + 1)
            elif next_page_extractor:
                # Use custom extractor
                current_url = next_page_extractor(parsed_data)
            else:
                # Try to find next page link automatically
                from bs4 import BeautifulSoup
                soup = BeautifulSoup(html, self.parser.parser)
                pagination_links = self.parser.extract_pagination_links(soup, current_url)
                
                # Simple heuristic: look for a link that seems like "next"
                current_url = None
                for link in pagination_links:
                    # Avoid going backwards or to the same page
                    if link != current_url and 'next' in link.lower():
                        current_url = link
                        break
                
                if not current_url and pagination_links:
                    # If no "next" found, just take the first pagination link
                    # that's different from current
                    for link in pagination_links:
                        if link != start_url:
                            current_url = link
                            break
        
        self.logger.info(f"Scraped {pages_scraped} pages in total")
        return all_data
    
    def scrape_numbered_pages(self, url_pattern: str, start_page: int = 1, 
                             end_page: int = 10) -> List[dict]:
        """
        Scrape numbered pages
        
        Args:
            url_pattern: URL pattern with {} placeholder for page number
            start_page: Starting page number
            end_page: Ending page number
            
        Returns:
            List of parsed data from all pages
        """
        all_data = []
        
        for page_num in range(start_page, end_page + 1):
            url = url_pattern.format(page_num)
            self.logger.info(f"Scraping page {page_num}: {url}")
            
            html = self.scraper.fetch(url)
            if not html:
                self.logger.warning(f"Failed to fetch page {page_num}: {url}")
                continue
            
            parsed_data = self.parser.parse(html, url)
            all_data.append(parsed_data)
        
        self.logger.info(f"Scraped {len(all_data)} pages in total")
        return all_data
