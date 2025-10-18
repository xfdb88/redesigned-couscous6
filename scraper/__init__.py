"""
Web Scraper Package
A Python-based web scraper using Requests and BeautifulSoup
"""

from .web_scraper import WebScraper
from .parser import DataParser
from .output import OutputHandler

__all__ = ['WebScraper', 'DataParser', 'OutputHandler']
__version__ = '1.0.0'
