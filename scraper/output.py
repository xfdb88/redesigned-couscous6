"""
Output Handler Module
Save extracted data to structured formats (CSV/JSON)
"""

import json
import csv
import os
from typing import List, Dict, Any, Optional
from datetime import datetime
import logging


class OutputHandler:
    """
    Handler for saving data in various formats
    """
    
    def __init__(self, output_dir: str = 'data'):
        """
        Initialize the output handler
        
        Args:
            output_dir: Directory to save output files
        """
        self.output_dir = output_dir
        self.logger = logging.getLogger(__name__)
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
    
    def save_json(self, data: Any, filename: Optional[str] = None) -> str:
        """
        Save data as JSON
        
        Args:
            data: Data to save
            filename: Output filename (optional, auto-generated if not provided)
            
        Returns:
            Path to saved file
        """
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'scraped_data_{timestamp}.json'
        
        filepath = os.path.join(self.output_dir, filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            self.logger.info(f"Data saved to JSON: {filepath}")
            return filepath
            
        except Exception as e:
            self.logger.error(f"Error saving JSON: {e}")
            raise
    
    def save_csv(self, data: List[Dict], filename: Optional[str] = None, 
                 fieldnames: Optional[List[str]] = None) -> str:
        """
        Save data as CSV
        
        Args:
            data: List of dictionaries to save
            filename: Output filename (optional, auto-generated if not provided)
            fieldnames: List of field names (optional, auto-detected if not provided)
            
        Returns:
            Path to saved file
        """
        if not data:
            self.logger.warning("No data to save to CSV")
            return ''
        
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'scraped_data_{timestamp}.csv'
        
        filepath = os.path.join(self.output_dir, filename)
        
        # Auto-detect fieldnames if not provided
        if fieldnames is None:
            fieldnames = list(data[0].keys()) if isinstance(data[0], dict) else []
        
        try:
            with open(filepath, 'w', encoding='utf-8', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(data)
            
            self.logger.info(f"Data saved to CSV: {filepath}")
            return filepath
            
        except Exception as e:
            self.logger.error(f"Error saving CSV: {e}")
            raise
    
    def save_links_csv(self, links: List[Dict[str, str]], filename: Optional[str] = None) -> str:
        """
        Save links to CSV (convenience method)
        
        Args:
            links: List of link dictionaries
            filename: Output filename
            
        Returns:
            Path to saved file
        """
        return self.save_csv(links, filename, fieldnames=['url', 'text'])
    
    def append_to_json(self, data: Any, filename: str) -> str:
        """
        Append data to existing JSON file
        
        Args:
            data: Data to append
            filename: JSON filename
            
        Returns:
            Path to file
        """
        filepath = os.path.join(self.output_dir, filename)
        
        try:
            # Read existing data
            existing_data = []
            if os.path.exists(filepath):
                with open(filepath, 'r', encoding='utf-8') as f:
                    existing_data = json.load(f)
            
            # Append new data
            if isinstance(existing_data, list):
                if isinstance(data, list):
                    existing_data.extend(data)
                else:
                    existing_data.append(data)
            else:
                existing_data = [existing_data, data]
            
            # Save updated data
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(existing_data, f, ensure_ascii=False, indent=2)
            
            self.logger.info(f"Data appended to JSON: {filepath}")
            return filepath
            
        except Exception as e:
            self.logger.error(f"Error appending to JSON: {e}")
            raise
