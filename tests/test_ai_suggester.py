"""
Unit tests for AI Suggester Module
Tests financial advisor logic and suggestion generation.
"""

import unittest
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from ai_suggester import FinancialAdvisor


class TestFinancialAdvisor(unittest.TestCase):
    """Test suite for FinancialAdvisor class."""

    def setUp(self):
        """Set up test advisor before each test."""
        self.advisor = FinancialAdvisor()

    # ==================== CATEGORY CLASSIFICATION TESTS ====================

    def test_categorize_needs(self):
        """Test categorizing needs expenses."""
        self.assertEqual(self.advisor.categorize_expense_type("Rent"), "needs")
        self.assertEqual(self.advisor.categorize_expense_type("Groceries"), "needs")
        self.assertEqual(self.advisor.categorize_expense_type("Utilities"), "needs")
        self.assertEqual(self.advisor.categorize_expense_type("Healthcare"), "needs")

    def test_categorize_wants(self):
        """Test categorizing wants expenses."""
        self.assertEqual(self.advisor.categorize_expense_type("Entertainment"), "wants")
        self.assertEqual(self.advisor.categorize_expense_type("Dining Out"), "wants")
        self.assertEqual(self.advisor.categorize_expense_type("Shopping"), "wants")
        self.assertEqual(self.advisor.categorize_expense_type("Vacation"), "wants")

    def test_categorize_savings(self):
        """Test categorizing savings expenses."""
        self.assertEqual(self.advisor.categorize_expense_type("Savings"), "savings")
        self.assertEqual(self.advisor.categorize_expense_type("Investment"), "savings")
        self.assertEqual(self.advisor.categorize_expense_type("Emergency Fund"), "savings")

    # ==================== 50/30/20 BREAKDOWN TESTS ====================

    def test_calculate_breakdown_empty(self):
        """Test breakdown calculation with no expenses."""
        breakdown = self.advisor.calculate_50_30_20_breakdown([])

        self.assertEqual(breakdown['needs']['amount'], 0.0)
        self.assertEqual(breakdown['wants']['amount'], 0.0)
        self.assertEqual(breakdown['savings']['amount'], 0.0)
        self.assertEqual(breakdown['total'], 0.0)

    def test_calculate_breakdown_balanced(self):
        """Test breakdown calculation with balanced expenses."""
        expenses = [
            {'category': 'Rent', 'total': 25000},
            {'category': 'Groceries', 'total': 10000},
            {'category': 'Entertainment', 'total': 8000},
            {'category': 'Shopping', 'total': 7000},
            {'category': 'Savings', 'total': 10000}
        ]

        breakdown = self.advisor.calculate_50_30_20_breakdown(expenses)

        self.assertEqual(breakdown['needs']['amount'], 35000)
        self.assertEqual(breakdown['wants']['amount'], 15000)
        self.assertEqual(breakdown['savings']['amount'], 10000)
        self.assertEqual(breakdown['total'], 60000)

    def test_calculate_breakdown_percentages(self):
        """Test breakdown percentage calculation."""
        expenses = [
            {'category': 'Rent', 'total': 50000},  # Needs
            {'category': 'Entertainment', 'total': 30000},  # Wants
            {'category': 'Savings', 'total': 20000}  # Savings
        ]

        breakdown = self.advisor.calculate_50_30_20_breakdown(expenses)

        self.assertAlmostEqual(breakdown['needs']['percentage'], 50.0, places=1)
        self.assertAlmostEqual(breakdown['wants']['percentage'], 30.0, places=1)
        self.assertAlmostEqual(breakdown['savings']['percentage'], 20.0, places=1)

    # ==================== SUGGESTIONS TESTS ====================

    def test_generate_suggestions_no_income(self):
        """Test suggestions with no income."""
        summary = {
            'total_income': 0,
            'total_expense': 0,
            'net_balance': 0,
            'expenses_by_category': []
        }

        suggestions = self.advisor.generate_suggestions(summary)
        self.assertTrue(len(suggestions) > 0)
        self.assertTrue(any("No income" in s for s in suggestions))

    def test_generate_suggestions_overspending(self):
        """Test suggestions for overspending."""
        summary = {
            'total_income': 50000,
            'total_expense': 55000,
            'net_balance': -5000,
            'expenses_by_category': [
                {'category': 'Rent', 'total': 30000},
                {'category': 'Entertainment', 'total': 25000}
            ]
        }

        suggestions = self.advisor.generate_suggestions(summary)
        self.assertTrue(len(suggestions) > 0)
        self.assertTrue(any("deficit" in s.lower() or "spending" in s.lower() for s in suggestions))

    def test_generate_suggestions_healthy(self):
        """Test suggestions for healthy finances."""
        summary = {
            'total_income': 100000,
            'total_expense': 60000,
            'net_balance': 40000,
            'expenses_by_category': [
                {'category': 'Rent', 'total': 35000},
                {'category': 'Groceries', 'total': 10000},
                {'category': 'Entertainment', 'total': 15000}
            ]
        }

        suggestions = self.advisor.generate_suggestions(summary)
        self.assertTrue(len(suggestions) > 0)

    # ==================== BUDGET RECOMMENDATIONS TESTS ====================

    def test_get_budget_recommendations(self):
        """Test budget recommendations generation."""
        recommendations = self.advisor.get_budget_recommendations(100000)

        self.assertEqual(recommendations['needs']['amount'], 50000)
        self.assertEqual(recommendations['needs']['percentage'], 50)
        self.assertEqual(recommendations['wants']['amount'], 30000)
        self.assertEqual(recommendations['wants']['percentage'], 30)
        self.assertEqual(recommendations['savings']['amount'], 20000)
        self.assertEqual(recommendations['savings']['percentage'], 20)
        self.assertEqual(recommendations['total_income'], 100000)

    # ==================== FINANCIAL HEALTH SCORE TESTS ====================

    def test_financial_health_score_no_data(self):
        """Test financial health score with no data."""
        summary = {
            'total_income': 0,
            'total_expense': 0,
            'expenses_by_category': []
        }

        score, rating = self.advisor.calculate_financial_health_score(summary)
        self.assertEqual(score, 0)
        self.assertEqual(rating, "No Data")

    def test_financial_health_score_excellent(self):
        """Test financial health score for excellent finances."""
        summary = {
            'total_income': 100000,
            'total_expense': 60000,
            'expenses_by_category': [
                {'category': 'Rent', 'total': 30000},
                {'category': 'Groceries', 'total': 15000},
                {'category': 'Entertainment', 'total': 10000},
                {'category': 'Savings', 'total': 5000}
            ]
        }

        score, rating = self.advisor.calculate_financial_health_score(summary)
        self.assertGreater(score, 70)

    def test_financial_health_score_poor(self):
        """Test financial health score for poor finances."""
        summary = {
            'total_income': 50000,
            'total_expense': 55000,
            'expenses_by_category': [
                {'category': 'Entertainment', 'total': 30000},
                {'category': 'Shopping', 'total': 25000}
            ]
        }

        score, rating = self.advisor.calculate_financial_health_score(summary)
        self.assertLess(score, 50)


if __name__ == '__main__':
    unittest.main()

