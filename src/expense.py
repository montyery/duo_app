"""
Expense model class
"""

from datetime import datetime


class Expense:
    """Represents a single expense entry"""
    
    def __init__(self, amount, category, description="", date=None, expense_id=None):
        """
        Initialize an expense
        
        Args:
            amount (float): The expense amount
            category (str): The expense category
            description (str): Optional description
            date (str): Optional date (ISO format)
            expense_id (int): Optional unique ID
        """
        self.id = expense_id
        self.amount = float(amount)
        self.category = category.strip().title()
        self.description = description.strip()
        self.date = date or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def to_dict(self):
        """Convert expense to dictionary"""
        return {
            "id": self.id,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create expense from dictionary"""
        return cls(
            amount=data["amount"],
            category=data["category"],
            description=data.get("description", ""),
            date=data.get("date"),
            expense_id=data.get("id")
        )
    
    def __str__(self):
        """String representation of expense"""
        desc = f" - {self.description}" if self.description else ""
        return f"${self.amount:.2f} | {self.category}{desc} | {self.date}"