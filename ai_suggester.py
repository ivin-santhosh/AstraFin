"""
AI Suggester Module for AstraFin Personal Finance Manager
Implements rule-based financial intelligence using the 50/30/20 budgeting rule
and other financial best practices.
"""

from typing import List, Dict, Tuple
from datetime import datetime


class FinancialAdvisor:
    """
    Rule-based financial advisor that provides actionable insights based on:
    - 50/30/20 Rule: 50% needs, 30% wants, 20% savings/debt
    - Spending patterns analysis
    - Budget optimization recommendations
    """

    # Standard expense categories mapping
    NEEDS_CATEGORIES = {
        'rent', 'mortgage', 'utilities', 'groceries', 'insurance',
        'healthcare', 'transportation', 'loan payment', 'bills'
    }

    WANTS_CATEGORIES = {
        'entertainment', 'dining out', 'shopping', 'hobbies',
        'vacation', 'subscriptions', 'gifts', 'luxury'
    }

    SAVINGS_CATEGORIES = {
        'savings', 'investment', 'emergency fund', 'retirement',
        'debt payment', 'education fund'
    }

    def __init__(self):
        """Initialize the Financial Advisor."""
        pass

    def categorize_expense_type(self, category: str) -> str:
        """
        Categorize an expense into needs, wants, or savings.

        Args:
            category: Transaction category

        Returns:
            'needs', 'wants', or 'savings'
        """
        category_lower = category.lower()

        if any(need in category_lower for need in self.NEEDS_CATEGORIES):
            return 'needs'
        elif any(want in category_lower for want in self.WANTS_CATEGORIES):
            return 'wants'
        elif any(saving in category_lower for saving in self.SAVINGS_CATEGORIES):
            return 'savings'
        else:
            # Default classification based on common patterns
            if any(word in category_lower for word in ['food', 'transport', 'medical', 'house']):
                return 'needs'
            elif any(word in category_lower for word in ['fun', 'leisure', 'sport', 'game']):
                return 'wants'
            else:
                return 'needs'  # Default to needs for safety

    def calculate_50_30_20_breakdown(self, expenses_by_category: List[Dict]) -> Dict:
        """
        Calculate the 50/30/20 breakdown from expense data.

        Args:
            expenses_by_category: List of {'category': str, 'total': float}

        Returns:
            Dictionary with needs, wants, and savings totals and percentages
        """
        needs_total = 0.0
        wants_total = 0.0
        savings_total = 0.0

        for expense in expenses_by_category:
            category = expense['category']
            amount = float(expense['total'])
            expense_type = self.categorize_expense_type(category)

            if expense_type == 'needs':
                needs_total += amount
            elif expense_type == 'wants':
                wants_total += amount
            elif expense_type == 'savings':
                savings_total += amount

        total_expenses = needs_total + wants_total + savings_total

        if total_expenses == 0:
            return {
                'needs': {'amount': 0.0, 'percentage': 0.0},
                'wants': {'amount': 0.0, 'percentage': 0.0},
                'savings': {'amount': 0.0, 'percentage': 0.0},
                'total': 0.0
            }

        return {
            'needs': {
                'amount': needs_total,
                'percentage': (needs_total / total_expenses) * 100
            },
            'wants': {
                'amount': wants_total,
                'percentage': (wants_total / total_expenses) * 100
            },
            'savings': {
                'amount': savings_total,
                'percentage': (savings_total / total_expenses) * 100
            },
            'total': total_expenses
        }

    def generate_suggestions(self, monthly_summary: Dict) -> List[str]:
        """
        Generate actionable financial suggestions based on monthly data.

        Args:
            monthly_summary: Dictionary with income, expenses, and category breakdowns

        Returns:
            List of suggestion strings
        """
        suggestions = []

        total_income = monthly_summary.get('total_income', 0)
        total_expense = monthly_summary.get('total_expense', 0)
        net_balance = monthly_summary.get('net_balance', 0)
        expenses_by_category = monthly_summary.get('expenses_by_category', [])

        # Handle no income case
        if total_income == 0:
            suggestions.append("⚠️ No income recorded this month. Start tracking your income to get personalized advice.")
            return suggestions

        # Calculate 50/30/20 breakdown
        breakdown = self.calculate_50_30_20_breakdown(expenses_by_category)

        needs_pct = breakdown['needs']['percentage']
        wants_pct = breakdown['wants']['percentage']
        savings_pct = breakdown['savings']['percentage']

        needs_amount = breakdown['needs']['amount']
        wants_amount = breakdown['wants']['amount']
        savings_amount = breakdown['savings']['amount']

        # 1. Overall Financial Health Check
        expense_ratio = (total_expense / total_income) * 100 if total_income > 0 else 0

        if net_balance < 0:
            suggestions.append(f"🚨 URGENT: You're spending {expense_ratio:.1f}% of your income! You have a deficit of ₹{abs(net_balance):,.2f}. Reduce expenses immediately.")
        elif expense_ratio > 95:
            suggestions.append(f"⚠️ Warning: You're spending {expense_ratio:.1f}% of your income. Try to save at least 10-20% monthly.")
        elif expense_ratio < 70:
            suggestions.append(f"✅ Excellent! You're spending only {expense_ratio:.1f}% of your income. Consider investing the surplus.")
        else:
            suggestions.append(f"👍 Good balance: You're spending {expense_ratio:.1f}% of your income. Aim to save 20% or more.")

        # 2. 50/30/20 Rule Analysis - NEEDS (50%)
        if total_expense > 0:
            if needs_pct > 60:
                overspend = needs_amount - (total_income * 0.50)
                suggestions.append(f"📊 Your NEEDS spending is {needs_pct:.1f}% (ideal: 50%). Try to reduce by ₹{overspend:,.2f}. Consider cheaper alternatives for utilities, groceries, or housing.")
            elif needs_pct < 40:
                suggestions.append(f"✅ Your NEEDS spending is {needs_pct:.1f}% - excellent control! Maintain this discipline.")
            else:
                suggestions.append(f"👍 Your NEEDS spending is {needs_pct:.1f}% - within ideal range (50%).")

        # 3. 50/30/20 Rule Analysis - WANTS (30%)
        if total_expense > 0:
            if wants_pct > 40:
                overspend = wants_amount - (total_income * 0.30)
                suggestions.append(f"🎯 Your WANTS spending is {wants_pct:.1f}% (ideal: 30%). Cut back by ₹{overspend:,.2f}. Review entertainment, dining out, and shopping expenses.")
            elif wants_pct < 20:
                suggestions.append(f"✅ Your WANTS spending is {wants_pct:.1f}% - great restraint! You can afford to enjoy a bit more.")
            else:
                suggestions.append(f"👍 Your WANTS spending is {wants_pct:.1f}% - balanced lifestyle!")

        # 4. 50/30/20 Rule Analysis - SAVINGS (20%)
        if total_expense > 0:
            ideal_savings = total_income * 0.20
            actual_savings = total_income - total_expense

            if actual_savings < ideal_savings * 0.5:  # Less than 10% saved
                shortfall = ideal_savings - actual_savings
                suggestions.append(f"💰 Your savings are {(actual_savings/total_income)*100:.1f}% (ideal: 20%). Try to save ₹{shortfall:,.2f} more. Set up automatic transfers to savings account.")
            elif actual_savings >= ideal_savings:
                suggestions.append(f"🌟 Outstanding! You're saving {(actual_savings/total_income)*100:.1f}% of income. Consider investing in mutual funds or fixed deposits.")
            else:
                suggestions.append(f"💪 You're saving {(actual_savings/total_income)*100:.1f}%. Push to reach 20% by cutting discretionary expenses.")

        # 5. Category-Specific Insights
        if expenses_by_category:
            # Find top spending category
            top_category = max(expenses_by_category, key=lambda x: x['total'])
            top_pct = (top_category['total'] / total_expense) * 100 if total_expense > 0 else 0

            if top_pct > 30:
                suggestions.append(f"📌 '{top_category['category']}' is your biggest expense at ₹{top_category['total']:,.2f} ({top_pct:.1f}%). Look for ways to optimize this category.")

            # Check for unusual spending patterns
            if len(expenses_by_category) > 5:
                avg_expense = total_expense / len(expenses_by_category)
                high_categories = [cat for cat in expenses_by_category if cat['total'] > avg_expense * 2]

                if high_categories:
                    cat_names = ', '.join([cat['category'] for cat in high_categories[:3]])
                    suggestions.append(f"🔍 High spending detected in: {cat_names}. Review these for potential savings.")

        # 6. Emergency Fund Recommendation
        monthly_expenses = total_expense
        if monthly_expenses > 0:
            emergency_fund_target = monthly_expenses * 6  # 6 months of expenses
            suggestions.append(f"🛡️ Build an emergency fund of ₹{emergency_fund_target:,.2f} (6 months of expenses) for financial security.")

        # 7. Positive Reinforcement
        if net_balance > 0 and expense_ratio < 80:
            suggestions.append(f"🎉 Great job! You have a surplus of ₹{net_balance:,.2f}. Keep up the good financial habits!")

        # 8. Budget Optimization Tips
        if total_expense > total_income * 0.8:
            suggestions.append("💡 Pro Tip: Use the envelope method - allocate cash for different categories to control spending.")

        if wants_amount > needs_amount * 0.6:
            suggestions.append("💡 Pro Tip: Implement a 24-hour rule - wait 24 hours before making non-essential purchases.")

        # 9. Investment Suggestions
        surplus = total_income - total_expense
        if surplus > total_income * 0.3:
            suggestions.append(f"💎 You have ₹{surplus:,.2f} surplus. Consider investing in: SIP mutual funds, PPF, or tax-saving ELSS funds.")

        # 10. Debt Management
        debt_categories = [cat for cat in expenses_by_category if 'loan' in cat['category'].lower() or 'debt' in cat['category'].lower()]
        if debt_categories:
            total_debt_payment = sum(cat['total'] for cat in debt_categories)
            debt_ratio = (total_debt_payment / total_income) * 100 if total_income > 0 else 0

            if debt_ratio > 40:
                suggestions.append(f"⚠️ Debt payments are {debt_ratio:.1f}% of income. Consider debt consolidation or refinancing for lower interest rates.")
            else:
                suggestions.append(f"✅ Debt payments are {debt_ratio:.1f}% of income - manageable level.")

        return suggestions

    def get_budget_recommendations(self, monthly_income: float) -> Dict:
        """
        Get recommended budget allocation based on 50/30/20 rule.

        Args:
            monthly_income: Monthly income amount

        Returns:
            Dictionary with recommended amounts for each category
        """
        return {
            'needs': {
                'amount': monthly_income * 0.50,
                'percentage': 50,
                'description': 'Essential expenses like rent, utilities, groceries, insurance'
            },
            'wants': {
                'amount': monthly_income * 0.30,
                'percentage': 30,
                'description': 'Discretionary spending like entertainment, dining out, hobbies'
            },
            'savings': {
                'amount': monthly_income * 0.20,
                'percentage': 20,
                'description': 'Savings, investments, emergency fund, debt repayment'
            },
            'total_income': monthly_income
        }

    def calculate_financial_health_score(self, monthly_summary: Dict) -> Tuple[int, str]:
        """
        Calculate a financial health score (0-100) based on multiple factors.

        Args:
            monthly_summary: Dictionary with financial data

        Returns:
            Tuple of (score: int, rating: str)
        """
        total_income = monthly_summary.get('total_income', 0)
        total_expense = monthly_summary.get('total_expense', 0)
        expenses_by_category = monthly_summary.get('expenses_by_category', [])

        if total_income == 0:
            return 0, "No Data"

        score = 0

        # Factor 1: Savings Rate (40 points)
        savings_rate = ((total_income - total_expense) / total_income) * 100
        if savings_rate >= 20:
            score += 40
        elif savings_rate >= 10:
            score += 30
        elif savings_rate >= 5:
            score += 20
        elif savings_rate >= 0:
            score += 10

        # Factor 2: 50/30/20 Adherence (30 points)
        breakdown = self.calculate_50_30_20_breakdown(expenses_by_category)

        needs_pct = breakdown['needs']['percentage']
        wants_pct = breakdown['wants']['percentage']

        needs_deviation = abs(needs_pct - 50)
        wants_deviation = abs(wants_pct - 30)

        if needs_deviation < 10 and wants_deviation < 10:
            score += 30
        elif needs_deviation < 20 and wants_deviation < 20:
            score += 20
        else:
            score += 10

        # Factor 3: Spending Diversity (15 points)
        num_categories = len(expenses_by_category)
        if 3 <= num_categories <= 8:
            score += 15
        elif num_categories > 0:
            score += 10

        # Factor 4: Net Positive Balance (15 points)
        if total_income > total_expense:
            score += 15
        elif total_income == total_expense:
            score += 8

        # Rating classification
        if score >= 85:
            rating = "Excellent"
        elif score >= 70:
            rating = "Good"
        elif score >= 50:
            rating = "Fair"
        elif score >= 30:
            rating = "Needs Improvement"
        else:
            rating = "Critical"

        return min(score, 100), rating


# Singleton instance
_advisor_instance = None

def get_financial_advisor() -> FinancialAdvisor:
    """Get singleton financial advisor instance."""
    global _advisor_instance
    if _advisor_instance is None:
        _advisor_instance = FinancialAdvisor()
    return _advisor_instance

