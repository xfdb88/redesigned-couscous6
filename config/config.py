"""
Example configuration file for web scraper
"""

# Basic scraper configuration
SCRAPER_CONFIG = {
    # HTTP Headers
    'headers': {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1'
    },
    
    # Proxy settings (optional)
    # Uncomment and configure if you need to use a proxy
    # 'proxy': {
    #     'http': 'http://proxy.example.com:8080',
    #     'https': 'https://proxy.example.com:8080'
    # },
    
    # Request delay in seconds (to be polite to servers)
    'delay': 1,
    
    # Request timeout in seconds
    'timeout': 10,
    
    # Whether to respect robots.txt
    'respect_robots': True
}

# Output configuration
OUTPUT_CONFIG = {
    'output_dir': 'data',
    'json_filename': 'scraped_data.json',
    'csv_filename': 'scraped_data.csv'
}

# Parser configuration
PARSER_CONFIG = {
    'parser': 'lxml'  # Options: 'lxml', 'html.parser', 'html5lib'
}

# Pagination configuration
PAGINATION_CONFIG = {
    'max_pages': 5,  # Maximum number of pages to scrape
    'page_pattern': None,  # e.g., 'https://example.com/page/{}'
}

# Example target URLs
# Modify these to your actual target websites
EXAMPLE_URLS = [
    # 'https://example.com/page1',
    # 'https://example.com/page2',
]
