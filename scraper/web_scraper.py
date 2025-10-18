"""
Web Scraper Class
Main class for web scraping with support for configuration, robots.txt, and request delays
"""

import time
import requests
from urllib.parse import urljoin, urlparse
from urllib.robotparser import RobotFileParser
from typing import Optional, Dict, List
import logging


class WebScraper:
    """
    Main web scraper class with support for:
    - Custom headers and proxy configuration
    - robots.txt compliance
    - Request delays
    - Exception handling
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """
        Initialize the web scraper
        
        Args:
            config: Configuration dictionary with optional settings:
                - headers: Dict of HTTP headers
                - proxy: Dict of proxy settings
                - delay: Request delay in seconds (default: 1)
                - timeout: Request timeout in seconds (default: 10)
                - respect_robots: Whether to respect robots.txt (default: True)
        """
        self.config = config or {}
        self.headers = self.config.get('headers', {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        self.proxy = self.config.get('proxy', {})
        self.delay = self.config.get('delay', 1)
        self.timeout = self.config.get('timeout', 10)
        self.respect_robots = self.config.get('respect_robots', True)
        self.session = requests.Session()
        self.session.headers.update(self.headers)
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
        
        # robots.txt cache
        self.robots_cache = {}
    
    def _get_robots_parser(self, url: str) -> RobotFileParser:
        """
        Get or create a robots.txt parser for the given URL
        
        Args:
            url: The URL to check robots.txt for
            
        Returns:
            RobotFileParser instance
        """
        parsed_url = urlparse(url)
        base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"
        
        if base_url not in self.robots_cache:
            robots_url = urljoin(base_url, '/robots.txt')
            rp = RobotFileParser()
            rp.set_url(robots_url)
            try:
                rp.read()
                self.robots_cache[base_url] = rp
                self.logger.info(f"Loaded robots.txt from {robots_url}")
            except Exception as e:
                self.logger.warning(f"Could not load robots.txt from {robots_url}: {e}")
                # Create a permissive parser
                rp = RobotFileParser()
                self.robots_cache[base_url] = rp
        
        return self.robots_cache[base_url]
    
    def can_fetch(self, url: str) -> bool:
        """
        Check if the URL can be fetched according to robots.txt
        
        Args:
            url: The URL to check
            
        Returns:
            True if allowed to fetch, False otherwise
        """
        if not self.respect_robots:
            return True
        
        try:
            rp = self._get_robots_parser(url)
            user_agent = self.headers.get('User-Agent', '*')
            return rp.can_fetch(user_agent, url)
        except Exception as e:
            self.logger.warning(f"Error checking robots.txt for {url}: {e}")
            return True  # Allow by default if check fails
    
    def fetch(self, url: str) -> Optional[str]:
        """
        Fetch the HTML content from a URL
        
        Args:
            url: The URL to fetch
            
        Returns:
            HTML content as string, or None if failed
        """
        # Check robots.txt
        if not self.can_fetch(url):
            self.logger.warning(f"robots.txt disallows fetching: {url}")
            return None
        
        try:
            # Add delay between requests
            time.sleep(self.delay)
            
            # Make request
            self.logger.info(f"Fetching: {url}")
            response = self.session.get(
                url,
                proxies=self.proxy if self.proxy else None,
                timeout=self.timeout
            )
            response.raise_for_status()
            response.encoding = response.apparent_encoding
            
            self.logger.info(f"Successfully fetched: {url} (Status: {response.status_code})")
            return response.text
            
        except requests.exceptions.Timeout:
            self.logger.error(f"Timeout error fetching {url}")
            return None
        except requests.exceptions.ConnectionError:
            self.logger.error(f"Connection error fetching {url}")
            return None
        except requests.exceptions.HTTPError as e:
            self.logger.error(f"HTTP error fetching {url}: {e}")
            return None
        except Exception as e:
            self.logger.error(f"Unexpected error fetching {url}: {e}")
            return None
    
    def fetch_multiple(self, urls: List[str]) -> Dict[str, Optional[str]]:
        """
        Fetch multiple URLs
        
        Args:
            urls: List of URLs to fetch
            
        Returns:
            Dictionary mapping URLs to their HTML content
        """
        results = {}
        for url in urls:
            results[url] = self.fetch(url)
        return results
    
    def close(self):
        """Close the session"""
        self.session.close()
