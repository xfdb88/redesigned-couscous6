"""
Data Parser Module
Parse and extract key information from HTML content
"""

from bs4 import BeautifulSoup
from typing import List, Dict, Optional
from urllib.parse import urljoin
import logging


class DataParser:
    """
    Parser for extracting structured data from HTML content
    """
    
    def __init__(self, parser: str = 'lxml'):
        """
        Initialize the parser
        
        Args:
            parser: The parser to use (default: lxml, alternatives: html.parser, html5lib)
        """
        self.parser = parser
        self.logger = logging.getLogger(__name__)
    
    def parse(self, html: str, base_url: Optional[str] = None) -> Dict:
        """
        Parse HTML and extract key information
        
        Args:
            html: HTML content as string
            base_url: Base URL for resolving relative links
            
        Returns:
            Dictionary containing parsed data
        """
        try:
            soup = BeautifulSoup(html, self.parser)
            
            data = {
                'title': self.extract_title(soup),
                'links': self.extract_links(soup, base_url),
                'content': self.extract_content(soup),
                'meta': self.extract_meta(soup),
                'headings': self.extract_headings(soup),
                'images': self.extract_images(soup, base_url)
            }
            
            return data
            
        except Exception as e:
            self.logger.error(f"Error parsing HTML: {e}")
            return {}
    
    def extract_title(self, soup: BeautifulSoup) -> str:
        """
        Extract page title
        
        Args:
            soup: BeautifulSoup object
            
        Returns:
            Page title
        """
        title_tag = soup.find('title')
        if title_tag:
            return title_tag.get_text().strip()
        
        # Try h1 as fallback
        h1_tag = soup.find('h1')
        if h1_tag:
            return h1_tag.get_text().strip()
        
        return ''
    
    def extract_links(self, soup: BeautifulSoup, base_url: Optional[str] = None) -> List[Dict[str, str]]:
        """
        Extract all links from the page
        
        Args:
            soup: BeautifulSoup object
            base_url: Base URL for resolving relative links
            
        Returns:
            List of dictionaries with link information
        """
        links = []
        for a_tag in soup.find_all('a', href=True):
            href = a_tag['href']
            text = a_tag.get_text().strip()
            
            # Resolve relative URLs
            if base_url:
                href = urljoin(base_url, href)
            
            links.append({
                'url': href,
                'text': text
            })
        
        return links
    
    def extract_content(self, soup: BeautifulSoup) -> str:
        """
        Extract main content from the page
        
        Args:
            soup: BeautifulSoup object
            
        Returns:
            Main content as text
        """
        # Remove script and style elements
        for script in soup(['script', 'style', 'nav', 'footer', 'header']):
            script.decompose()
        
        # Try to find main content area
        content_tags = ['article', 'main', 'div[class*="content"]', 'div[id*="content"]']
        for tag in content_tags:
            content = soup.select_one(tag)
            if content:
                return content.get_text(separator='\n', strip=True)
        
        # Fallback to body
        body = soup.find('body')
        if body:
            return body.get_text(separator='\n', strip=True)
        
        return soup.get_text(separator='\n', strip=True)
    
    def extract_meta(self, soup: BeautifulSoup) -> Dict[str, str]:
        """
        Extract meta information
        
        Args:
            soup: BeautifulSoup object
            
        Returns:
            Dictionary of meta information
        """
        meta_info = {}
        
        # Extract meta tags
        for meta in soup.find_all('meta'):
            name = meta.get('name') or meta.get('property')
            content = meta.get('content')
            if name and content:
                meta_info[name] = content
        
        return meta_info
    
    def extract_headings(self, soup: BeautifulSoup) -> Dict[str, List[str]]:
        """
        Extract all headings
        
        Args:
            soup: BeautifulSoup object
            
        Returns:
            Dictionary of headings by level
        """
        headings = {}
        for i in range(1, 7):
            h_tag = f'h{i}'
            headings[h_tag] = [h.get_text().strip() for h in soup.find_all(h_tag)]
        
        return headings
    
    def extract_images(self, soup: BeautifulSoup, base_url: Optional[str] = None) -> List[Dict[str, str]]:
        """
        Extract all images
        
        Args:
            soup: BeautifulSoup object
            base_url: Base URL for resolving relative links
            
        Returns:
            List of dictionaries with image information
        """
        images = []
        for img in soup.find_all('img'):
            src = img.get('src', '')
            alt = img.get('alt', '')
            
            # Resolve relative URLs
            if base_url and src:
                src = urljoin(base_url, src)
            
            if src:
                images.append({
                    'src': src,
                    'alt': alt
                })
        
        return images
    
    def extract_pagination_links(self, soup: BeautifulSoup, base_url: Optional[str] = None) -> List[str]:
        """
        Extract pagination links
        
        Args:
            soup: BeautifulSoup object
            base_url: Base URL for resolving relative links
            
        Returns:
            List of pagination URLs
        """
        pagination_urls = []
        
        # Common pagination patterns
        pagination_selectors = [
            'a[rel="next"]',
            '.pagination a',
            '.pager a',
            'nav a',
            'a[class*="page"]',
            'a[class*="next"]'
        ]
        
        for selector in pagination_selectors:
            for link in soup.select(selector):
                href = link.get('href')
                if href and base_url:
                    href = urljoin(base_url, href)
                    if href and href not in pagination_urls:
                        pagination_urls.append(href)
        
        return pagination_urls
