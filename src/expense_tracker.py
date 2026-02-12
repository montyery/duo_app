"""
Main Expense Tracker application logic
"""

from src.expense import Expense
from src.storage import Storage


class ExpenseTracker:
    """Main application class for expense tracking"""

    def __init__(self, storage_path="data/expenses.json"):
        """
        Initialize expense tracker

        Args:
            storage_path (str): Path to storage file
        """
        self.storage = Storage(storage_path)
        self.expenses = []
        self.load_expenses()

    def load_expenses(self):
        """Load expenses from storage"""
        expense_data = self.storage.load_expenses()
        self.expenses = [Expense.from_dict(data) for data in expense_data]

        # Assign IDs if not present
        for i, expense in enumerate(self.expenses):
            if expense.id is None:
                expense.id = i + 1

    def save_expenses(self):
        """Save expenses to storage"""
        expense_data = [expense.to_dict() for expense in self.expenses]
        self.storage.save_expenses(expense_data)

    def add_expense(self, amount, category, description=""):
        """
        Add a new expense

        Args:
            amount (float): Expense amount
            category (str): Expense category
            description (str): Optional description

        Returns:
            Expense: The created expense object
        """
        new_id = max([e.id for e in self.expenses], default=0) + 1
        expense = Expense(amount, category, description, expense_id=new_id)
        self.expenses.append(expense)
        self.save_expenses()
        return expense

    def get_all_expenses(self):
        """Get all expenses"""
        return sorted(self.expenses, key=lambda x: x.date, reverse=True)

    def get_expense_by_id(self, expense_id):
        """Get expense by ID"""
        for expense in self.expenses:
            if expense.id == expense_id:
                return expense
        return None

    def delete_expense(self, expense_id):
        """Delete expense by ID"""
        expense = self.get_expense_by_id(expense_id)
        if expense:
            self.expenses.remove(expense)
            self.save_expenses()
            return True
        return False

    def get_total(self):
        """Calculate total of all expenses"""
        return sum(expense.amount for expense in self.expenses)

    def get_expenses_by_category(self, category):
        """Get expenses filtered by category"""
        return [e for e in self.expenses if e.category.lower() == category.lower()]

    def get_category_totals(self):
        """Get total spending by category"""
        totals = {}
        for expense in self.expenses:
            category = expense.category
            totals[category] = totals.get(category, 0) + expense.amount
        return totals

    def clear_all_expenses(self):
        """Clear all expenses"""
        self.expenses = []
        self.storage.clear_all()
