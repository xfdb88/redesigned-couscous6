"""
Main application script
Example usage of the web scraper
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scraper.web_scraper import WebScraper
from scraper.parser import DataParser
from scraper.output import OutputHandler
from scraper.pagination import PaginationHandler
from config.config import SCRAPER_CONFIG, PARSER_CONFIG, OUTPUT_CONFIG, PAGINATION_CONFIG


def scrape_single_page(url: str):
    """
    Scrape a single page
    
    Args:
        url: URL to scrape
    """
    print(f"\n=== Scraping single page: {url} ===\n")
    
    # Initialize components
    scraper = WebScraper(SCRAPER_CONFIG)
    parser = DataParser(PARSER_CONFIG['parser'])
    output = OutputHandler(OUTPUT_CONFIG['output_dir'])
    
    try:
        # Fetch HTML
        html = scraper.fetch(url)
        if not html:
            print(f"Failed to fetch {url}")
            return
        
        # Parse data
        data = parser.parse(html, url)
        
        # Display results
        print(f"Title: {data.get('title', 'N/A')}")
        print(f"Number of links: {len(data.get('links', []))}")
        print(f"Number of images: {len(data.get('images', []))}")
        print(f"Content length: {len(data.get('content', ''))} characters")
        
        # Save to JSON
        json_file = output.save_json(data, 'single_page.json')
        print(f"\nData saved to: {json_file}")
        
        # Save links to CSV
        if data.get('links'):
            csv_file = output.save_links_csv(data['links'], 'links.csv')
            print(f"Links saved to: {csv_file}")
    
    finally:
        scraper.close()


def scrape_multiple_pages(start_url: str, max_pages: int = 5):
    """
    Scrape multiple pages with pagination
    
    Args:
        start_url: Starting URL
        max_pages: Maximum number of pages to scrape
    """
    print(f"\n=== Scraping multiple pages starting from: {start_url} ===\n")
    
    # Initialize components
    scraper = WebScraper(SCRAPER_CONFIG)
    parser = DataParser(PARSER_CONFIG['parser'])
    output = OutputHandler(OUTPUT_CONFIG['output_dir'])
    pagination = PaginationHandler(scraper, parser)
    
    try:
        # Scrape pages
        all_data = pagination.scrape_pages(
            start_url,
            max_pages=max_pages,
            page_pattern=PAGINATION_CONFIG.get('page_pattern')
        )
        
        # Display results
        print(f"\nScraped {len(all_data)} pages")
        for i, data in enumerate(all_data, 1):
            print(f"Page {i}: {data.get('title', 'N/A')}")
        
        # Save all data
        json_file = output.save_json(all_data, 'multiple_pages.json')
        print(f"\nAll data saved to: {json_file}")
        
        # Collect and save all links
        all_links = []
        for data in all_data:
            all_links.extend(data.get('links', []))
        
        if all_links:
            csv_file = output.save_links_csv(all_links, 'all_links.csv')
            print(f"All links saved to: {csv_file}")
    
    finally:
        scraper.close()


def scrape_numbered_pages(url_pattern: str, start_page: int = 1, end_page: int = 5):
    """
    Scrape numbered pages
    
    Args:
        url_pattern: URL pattern with {} placeholder
        start_page: Starting page number
        end_page: Ending page number
    """
    print(f"\n=== Scraping numbered pages: {url_pattern} ===\n")
    
    # Initialize components
    scraper = WebScraper(SCRAPER_CONFIG)
    parser = DataParser(PARSER_CONFIG['parser'])
    output = OutputHandler(OUTPUT_CONFIG['output_dir'])
    pagination = PaginationHandler(scraper, parser)
    
    try:
        # Scrape pages
        all_data = pagination.scrape_numbered_pages(url_pattern, start_page, end_page)
        
        # Display results
        print(f"\nScraped {len(all_data)} pages")
        for i, data in enumerate(all_data, 1):
            print(f"Page {i}: {data.get('title', 'N/A')}")
        
        # Save data
        json_file = output.save_json(all_data, 'numbered_pages.json')
        print(f"\nAll data saved to: {json_file}")
    
    finally:
        scraper.close()


def main():
    """Main function with example usage"""
    print("=== Web Scraper Example ===")
    print("\nThis is an example script. Please modify the URLs in the code")
    print("or use the functions with your target URLs.\n")
    
    # Example 1: Scrape a single page
    # Uncomment and modify the URL below
    # scrape_single_page('https://example.com')
    
    # Example 2: Scrape multiple pages with auto-detected pagination
    # Uncomment and modify the URL below
    # scrape_multiple_pages('https://example.com/page1', max_pages=3)
    
    # Example 3: Scrape numbered pages
    # Uncomment and modify the URL pattern below
    # scrape_numbered_pages('https://example.com/page/{}', start_page=1, end_page=5)
    
    print("\nTo use this scraper:")
    print("1. Edit this file and uncomment one of the example function calls above")
    print("2. Replace the example URLs with your target URLs")
    print("3. Run the script again")
    print("\nOr import the functions in your own script:")
    print("  from main import scrape_single_page, scrape_multiple_pages")
    print("  scrape_single_page('https://your-target-url.com')")


if __name__ == '__main__':
    main()
