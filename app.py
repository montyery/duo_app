#!/usr/bin/env python3
"""
Expense Tracker - Flask Web Application
"""

from flask import Flask, render_template, request, redirect, url_for, flash
from src.expense_tracker import ExpenseTracker

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'

# Initialize expense tracker
tracker = ExpenseTracker()


@app.route('/')
def index():
    total_expenses = len(tracker.get_all_expenses())
    total_spent = tracker.get_total()
    categories = len(tracker.get_category_totals())
    
    return render_template('index.html',
                           total_expenses=total_expenses,
                           total_spent=total_spent,
                           categories=categories)


@app.route('/add', methods=['GET', 'POST'])
def add_expense():
    if request.method == 'POST':
        try:
            amount = float(request.form.get('amount'))
            category = request.form.get('category')
            description = request.form.get('description', '')

            if amount <= 0:
                flash('Amount must be positive!', 'danger')
                return redirect(url_for('add_expense'))

            if not category:
                flash('Category is required!', 'danger')
                return redirect(url_for('add_expense'))

            tracker.add_expense(amount, category, description)
            flash('Expense added successfully!', 'success')
            return redirect(url_for('view_expenses'))

        except ValueError:
            flash('Invalid amount!', 'danger')
            return redirect(url_for('add_expense'))

    categories = list(tracker.get_category_totals().keys())
    return render_template('add_expense.html', categories=categories)


@app.route('/expenses')
def view_expenses():
    expenses = tracker.get_all_expenses()
    total = tracker.get_total()
    return render_template('view_expenses.html', expenses=expenses, total=total)


@app.route('/summary')
def summary():
    category_totals = tracker.get_category_totals()
    total = tracker.get_total()

    summary_data = []
    for category, amount in category_totals.items():
        percentage = (amount / total * 100) if total > 0 else 0
        summary_data.append({
            'category': category,
            'amount': amount,
            'percentage': percentage
        })

    return render_template('summary.html', summary_data=summary_data, total=total)


@app.route('/delete/<int:expense_id>')
def delete_expense(expense_id):
    if tracker.delete_expense(expense_id):
        flash('Expense deleted!', 'success')
    else:
        flash('Expense not found!', 'danger')
    return redirect(url_for('view_expenses'))


@app.route('/clear', methods=['POST'])
def clear_all():
    tracker.clear_all_expenses()
    flash('All expenses cleared!', 'warning')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
