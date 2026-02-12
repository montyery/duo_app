"""
Storage handler for expense data
"""

import json
import os
from pathlib import Path


class Storage:
    """Handles reading and writing expense data to JSON file"""
    
    def __init__(self, filepath="data/expenses.json"):
        """
        Initialize storage
        
        Args:
            filepath (str): Path to JSON storage file
        """
        self.filepath = filepath
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Create data directory and file if they don't exist"""
        # Create directory
        directory = os.path.dirname(self.filepath)
        if directory:
            Path(directory).mkdir(parents=True, exist_ok=True)
        
        # Create file with empty list if it doesn't exist
        if not os.path.exists(self.filepath):
            with open(self.filepath, 'w') as f:
                json.dump([], f)
    
    def load_expenses(self):
        """
        Load all expenses from file
        
        Returns:
            list: List of expense dictionaries
        """
        try:
            with open(self.filepath, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def save_expenses(self, expenses):
        """
        Save expenses to file
        
        Args:
            expenses (list): List of expense dictionaries
        """
        with open(self.filepath, 'w') as f:
            json.dump(expenses, f, indent=2)
    
    def clear_all(self):
        """Clear all expenses"""
        self.save_expenses([])