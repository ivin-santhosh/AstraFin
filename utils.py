"""
Utility functions for AstraFin
"""

import bcrypt
from datetime import datetime, timedelta
import calendar


def hash_password(password):
    """Hash a password using bcrypt"""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')


def verify_password(password, hashed):
    """Verify a password against its hash"""
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))


def format_currency(amount):
    """Format amount as currency"""
    return f"₹{amount:,.2f}"


def get_month_range(month, year):
    """Get start and end date for a given month"""
    start_date = f"{year}-{month:02d}-01"
    last_day = calendar.monthrange(year, month)[1]
    end_date = f"{year}-{month:02d}-{last_day}"
    return start_date, end_date


def calculate_savings(income, expenses):
    """Calculate savings"""
    return income - expenses


def apply_50_30_20_rule(monthly_income):
    """Apply 50/30/20 budget rule"""
    return {
        'needs': monthly_income * 0.50,
        'wants': monthly_income * 0.30,
        'savings': monthly_income * 0.20
    }


def calculate_emergency_fund_target(monthly_expenses):
    """Calculate emergency fund target (3-6 months of expenses)"""
    return {
        'minimum': monthly_expenses * 3,
        'recommended': monthly_expenses * 6
    }


def analyze_spending_pattern(expenses_by_category, total_income):
    """Analyze spending patterns and provide suggestions"""
    suggestions = []
    total_expenses = sum(cat[1] for cat in expenses_by_category)

    if not expenses_by_category:
        return ["No expenses recorded yet. Start tracking to get personalized suggestions!"]

    # Calculate percentages
    for category, amount in expenses_by_category:
        percentage = (amount / total_income * 100) if total_income > 0 else 0

        # Check against 50/30/20 rule categories
        if category.lower() in ['food', 'housing', 'insurance', 'utilities', 'transportation']:
            # Needs category
            if percentage > 15:  # Individual category shouldn't exceed 15% for needs
                suggestions.append(f"⚠️ Your {category} spending is {percentage:.1f}% of income. Consider reducing it.")

        elif category.lower() in ['entertainment', 'shopping', 'dining', 'travel']:
            # Wants category
            if percentage > 10:  # Individual want category shouldn't exceed 10%
                suggestions.append(f"💡 {category} is consuming {percentage:.1f}% of your income. Try cutting back by 20% to save ₹{amount * 0.2:.2f}.")

    # Overall spending check
    if total_expenses > total_income * 0.80:
        savings_rate = ((total_income - total_expenses) / total_income * 100) if total_income > 0 else 0
        suggestions.append(f"⚠️ You're spending {(total_expenses/total_income*100):.1f}% of your income! Your savings rate is only {savings_rate:.1f}%.")
        suggestions.append(f"🎯 Aim to save at least 20% (₹{total_income * 0.20:.2f}) per month.")

    # Find the highest expense category
    if expenses_by_category:
        highest_cat, highest_amt = expenses_by_category[0]
        suggestions.append(f"📊 Your highest expense is {highest_cat} at ₹{highest_amt:.2f}. Focus on optimizing this first.")

    # Rule of 72 suggestion
    potential_savings = total_income * 0.20
    if potential_savings > 0:
        years_to_double = 72 / 8  # Assuming 8% return
        suggestions.append(f"💰 Rule of 72: If you save ₹{potential_savings:.2f}/month at 8% return, your money doubles in {years_to_double:.1f} years!")

    return suggestions if suggestions else ["✅ Great! Your spending is well-balanced. Keep it up!"]


def check_budget_alerts(spent_amount, budget_amount):
    """Check if budget alerts should be triggered"""
    percentage = (spent_amount / budget_amount * 100) if budget_amount > 0 else 0

    alerts = []
    if percentage >= 90:
        alerts.append(('90%', '🔴 90% budget limit reached!'))
    elif percentage >= 80:
        alerts.append(('80%', '🟠 80% budget limit reached!'))
    elif percentage >= 50:
        alerts.append(('50%', '🟡 50% budget limit reached!'))

    return alerts


def get_savings_rules():
    """Get all 7 money-saving rules"""
    return {
        '50/30/20 Budget Rule': {
            'description': 'Allocate 50% to needs, 30% to wants, 20% to savings',
            'categories': {
                'Needs (50%)': ['Food', 'Housing', 'Insurance', 'Utilities', 'Transportation'],
                'Wants (30%)': ['Travel', 'Entertainment', 'Shopping', 'Dining Out'],
                'Savings (20%)': ['Emergency Fund', 'Investments', 'Retirement', 'Debt Payments']
            }
        },
        '1% Rule for Impulse Buys': {
            'description': 'If item costs >1% of annual income, wait 3 days before buying',
            'tip': "You'll often realize you don't need it"
        },
        'Rule of 72': {
            'description': 'Divide 72 by interest rate to find years to double money',
            'example': '8% return = 72/8 = 9 years to double'
        },
        '3X Emergency Fund': {
            'description': 'Keep 3-6X monthly income in emergency fund',
            'tip': 'When rainy day comes, you\'ll weather the storm'
        },
        'Automation Rule': {
            'description': 'Automate savings and investments',
            'tip': 'Save and invest before you see the money'
        },
        'Item In, Item Out': {
            'description': 'Buy one item, donate/sell another',
            'tip': 'Minimalism helps manage possessions and maintain equilibrium'
        }
    }


def calculate_impulse_buy_threshold(annual_income):
    """Calculate 1% threshold for impulse purchases"""
    return annual_income * 0.01


def validate_email(email):
    """Basic email validation"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def get_current_month_year():
    """Get current month and year"""
    now = datetime.now()
    return now.month, now.year


def format_date(date_str):
    """Format date string"""
    try:
        date_obj = datetime.strptime(date_str, '%Y-%m-%d')
        return date_obj.strftime('%d %b %Y')
    except:
        return date_str

