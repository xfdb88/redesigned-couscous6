"""
Example usage demonstrating the scraper functionality
This demonstrates the scraper functionality using a local HTML file
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scraper.web_scraper import WebScraper
from scraper.parser import DataParser
from scraper.output import OutputHandler


def demo_scraper():
    """
    Demo the scraper with a simple HTML example
    """
    print("\n=== Web Scraper Demo ===\n")
    
    # Create a sample HTML file for demonstration
    sample_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Sample Web Page for Scraping Demo</title>
        <meta name="description" content="This is a demo page">
        <meta name="keywords" content="web scraping, python, demo">
    </head>
    <body>
        <header>
            <h1>Welcome to Web Scraper Demo</h1>
            <nav>
                <a href="/home">Home</a>
                <a href="/about">About</a>
                <a href="/contact">Contact</a>
            </nav>
        </header>
        
        <main>
            <article>
                <h2>Main Article Title</h2>
                <p>This is the first paragraph of the main content. 
                   Web scraping is the process of extracting data from websites.</p>
                <p>This is the second paragraph with more information about 
                   how to use this scraper tool.</p>
                
                <h3>Features</h3>
                <ul>
                    <li>Extract titles and headings</li>
                    <li>Parse links and images</li>
                    <li>Save data in JSON/CSV formats</li>
                </ul>
                
                <img src="/images/demo1.jpg" alt="Demo Image 1">
                <img src="/images/demo2.jpg" alt="Demo Image 2">
                
                <h3>External Links</h3>
                <a href="https://github.com">GitHub</a>
                <a href="https://python.org">Python</a>
            </article>
        </main>
        
        <footer>
            <p>Copyright 2025</p>
        </footer>
    </body>
    </html>
    """
    
    # Initialize components with minimal delay for demo
    config = {
        'delay': 0.5,
        'timeout': 10,
        'respect_robots': False  # Not needed for local demo
    }
    
    parser = DataParser()
    output = OutputHandler('data')
    
    try:
        print("Parsing sample HTML...\n")
        
        # Parse data directly from HTML string
        data = parser.parse(sample_html, 'http://example.com')
        
        # Display extracted information
        print("=== Extracted Information ===\n")
        print(f"Title: {data.get('title', 'N/A')}")
        print(f"\nHeadings:")
        for level, headings in data.get('headings', {}).items():
            if headings:
                print(f"  {level}: {headings}")
        
        print(f"\nNumber of links: {len(data.get('links', []))}")
        print("Links:")
        for link in data.get('links', [])[:5]:  # Show first 5 links
            print(f"  - {link['text']}: {link['url']}")
        
        print(f"\nNumber of images: {len(data.get('images', []))}")
        print("Images:")
        for img in data.get('images', []):
            print(f"  - {img['alt']}: {img['src']}")
        
        print(f"\nMeta information:")
        for key, value in data.get('meta', {}).items():
            print(f"  {key}: {value}")
        
        print(f"\nContent preview (first 200 chars):")
        content = data.get('content', '')
        print(f"{content[:200]}...")
        
        # Save to JSON
        print("\n=== Saving Data ===\n")
        json_file = output.save_json(data, 'demo_result.json')
        print(f"✓ Data saved to: {json_file}")
        
        # Save links to CSV
        if data.get('links'):
            csv_file = output.save_links_csv(data['links'], 'demo_links.csv')
            print(f"✓ Links saved to: {csv_file}")
        
        print("\n✓ Demo completed successfully!")
        print("\nThis demo shows how to:")
        print("  1. Parse HTML content")
        print("  2. Extract various elements (title, links, images, headings)")
        print("  3. Save data in JSON and CSV formats")
        print("\nTo use with real websites:")
        print("  - Edit main.py and add your target URLs")
        print("  - The scraper will automatically fetch and parse web pages")
        print("  - It respects robots.txt and includes request delays")
    
    except Exception as e:
        print(f"Error during demo: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    demo_scraper()
