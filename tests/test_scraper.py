"""
Basic tests for the web scraper
"""

import unittest
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scraper.web_scraper import WebScraper
from scraper.parser import DataParser
from scraper.output import OutputHandler


class TestWebScraper(unittest.TestCase):
    """Test WebScraper class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.scraper = WebScraper()
    
    def tearDown(self):
        """Clean up"""
        self.scraper.close()
    
    def test_scraper_initialization(self):
        """Test scraper initializes correctly"""
        self.assertIsNotNone(self.scraper)
        self.assertIsNotNone(self.scraper.session)
        self.assertEqual(self.scraper.delay, 1)
        self.assertEqual(self.scraper.timeout, 10)
        self.assertTrue(self.scraper.respect_robots)
    
    def test_scraper_with_config(self):
        """Test scraper with custom config"""
        config = {
            'delay': 2,
            'timeout': 20,
            'respect_robots': False
        }
        scraper = WebScraper(config)
        self.assertEqual(scraper.delay, 2)
        self.assertEqual(scraper.timeout, 20)
        self.assertFalse(scraper.respect_robots)
        scraper.close()


class TestDataParser(unittest.TestCase):
    """Test DataParser class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.parser = DataParser()
    
    def test_parser_initialization(self):
        """Test parser initializes correctly"""
        self.assertIsNotNone(self.parser)
        self.assertEqual(self.parser.parser, 'lxml')
    
    def test_extract_title(self):
        """Test title extraction"""
        html = "<html><head><title>Test Page</title></head><body></body></html>"
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(html, 'lxml')
        title = self.parser.extract_title(soup)
        self.assertEqual(title, "Test Page")
    
    def test_extract_links(self):
        """Test link extraction"""
        html = '''<html><body>
            <a href="http://example.com">Example</a>
            <a href="/relative">Relative Link</a>
        </body></html>'''
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(html, 'lxml')
        links = self.parser.extract_links(soup, 'http://test.com')
        self.assertEqual(len(links), 2)
        self.assertEqual(links[0]['text'], 'Example')
    
    def test_parse_full_page(self):
        """Test full page parsing"""
        html = '''<html>
            <head><title>Test Page</title></head>
            <body>
                <h1>Main Heading</h1>
                <a href="http://example.com">Link</a>
                <img src="/image.jpg" alt="Test Image">
                <p>Some content here</p>
            </body>
        </html>'''
        data = self.parser.parse(html, 'http://test.com')
        self.assertEqual(data['title'], 'Test Page')
        self.assertGreater(len(data['links']), 0)
        self.assertGreater(len(data['images']), 0)
        self.assertIn('content', data)


class TestOutputHandler(unittest.TestCase):
    """Test OutputHandler class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_dir = '/tmp/test_output'
        self.output = OutputHandler(self.test_dir)
    
    def tearDown(self):
        """Clean up test files"""
        import shutil
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)
    
    def test_output_initialization(self):
        """Test output handler initializes correctly"""
        self.assertIsNotNone(self.output)
        self.assertTrue(os.path.exists(self.test_dir))
    
    def test_save_json(self):
        """Test JSON saving"""
        data = {'test': 'data', 'number': 123}
        filepath = self.output.save_json(data, 'test.json')
        self.assertTrue(os.path.exists(filepath))
        
        # Verify content
        import json
        with open(filepath, 'r') as f:
            loaded_data = json.load(f)
        self.assertEqual(loaded_data, data)
    
    def test_save_csv(self):
        """Test CSV saving"""
        data = [
            {'name': 'Item 1', 'value': '100'},
            {'name': 'Item 2', 'value': '200'}
        ]
        filepath = self.output.save_csv(data, 'test.csv')
        self.assertTrue(os.path.exists(filepath))
        
        # Verify content
        import csv
        with open(filepath, 'r') as f:
            reader = csv.DictReader(f)
            rows = list(reader)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]['name'], 'Item 1')


if __name__ == '__main__':
    unittest.main()
