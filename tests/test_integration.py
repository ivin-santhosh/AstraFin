"""
Integration tests for AstraFin Personal Finance Manager
Tests the complete workflow from user creation to report generation.
"""

import unittest
import os
import sys
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from database import DatabaseManager
from ai_suggester import FinancialAdvisor
from charts import ChartGenerator


class TestIntegration(unittest.TestCase):
    """Integration test suite for complete workflow."""

    def setUp(self):
        """Set up test environment."""
        # Use absolute path for test database
        test_dir = os.path.dirname(os.path.abspath(__file__))
        self.test_db = os.path.join(test_dir, "test_integration.db")
        self.db = DatabaseManager(self.test_db)
        self.advisor = FinancialAdvisor()
        self.charts = ChartGenerator()

    def tearDown(self):
        """Clean up test environment."""
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    def test_complete_user_workflow(self):
        """Test complete user workflow from signup to reports."""

        # Step 1: Create user
        success, message = self.db.create_user("integrationuser", "password123", "test@test.com")
        self.assertTrue(success)

        # Step 2: Login
        success, user_id = self.db.verify_user("integrationuser", "password123")
        self.assertTrue(success)
        self.assertIsNotNone(user_id)

        # Step 3: Add income transactions
        self.db.add_transaction(user_id, 50000, "Salary", "income", "Monthly salary")
        self.db.add_transaction(user_id, 10000, "Freelance", "income", "Side project")

        # Step 4: Add expense transactions
        self.db.add_transaction(user_id, 15000, "Rent", "expense", "House rent")
        self.db.add_transaction(user_id, 8000, "Groceries", "expense", "Monthly groceries")
        self.db.add_transaction(user_id, 3000, "Utilities", "expense", "Electricity & water")
        self.db.add_transaction(user_id, 5000, "Entertainment", "expense", "Movies & dining")
        self.db.add_transaction(user_id, 2000, "Shopping", "expense", "Clothes")
        self.db.add_transaction(user_id, 7000, "Transportation", "expense", "Fuel & maintenance")

        # Step 5: Get monthly summary
        now = datetime.now()
        summary = self.db.get_monthly_summary(user_id, now.year, now.month)

        self.assertEqual(summary['total_income'], 60000)
        self.assertEqual(summary['total_expense'], 40000)
        self.assertEqual(summary['net_balance'], 20000)
        self.assertTrue(len(summary['expenses_by_category']) > 0)

        # Step 6: Calculate 50/30/20 breakdown
        breakdown = self.advisor.calculate_50_30_20_breakdown(summary['expenses_by_category'])
        self.assertGreater(breakdown['total'], 0)

        # Step 7: Generate AI suggestions
        suggestions = self.advisor.generate_suggestions(summary)
        self.assertTrue(len(suggestions) > 0)

        # Step 8: Calculate financial health score
        score, rating = self.advisor.calculate_financial_health_score(summary)
        self.assertGreater(score, 0)
        self.assertIn(rating, ["Excellent", "Good", "Fair", "Needs Improvement", "Critical"])

        # Step 9: Generate charts
        if summary['expenses_by_category']:
            chart_buf = self.charts.generate_expense_pie_chart(summary['expenses_by_category'])
            self.assertIsNotNone(chart_buf)
            self.assertGreater(len(chart_buf.getvalue()), 0)

        print(f"\n✅ Integration Test Results:")
        print(f"   User ID: {user_id}")
        print(f"   Total Income: ₹{summary['total_income']:,.2f}")
        print(f"   Total Expense: ₹{summary['total_expense']:,.2f}")
        print(f"   Net Balance: ₹{summary['net_balance']:,.2f}")
        print(f"   Financial Health Score: {score}/100 ({rating})")
        print(f"   AI Suggestions: {len(suggestions)} generated")

    def test_500_transactions_performance(self):
        """Test handling 500+ transactions."""

        # Create user
        success, message = self.db.create_user("perfuser", "password123")
        self.assertTrue(success)

        success, user_id = self.db.verify_user("perfuser", "password123")
        self.assertTrue(success)

        # Add 500+ transactions
        categories = ["Groceries", "Entertainment", "Shopping", "Transportation", "Utilities"]
        types = ["income", "expense"]

        print("\n⏱️  Performance Test: Adding 500+ transactions...")
        start_time = datetime.now()

        for i in range(550):
            trans_type = "income" if i % 10 == 0 else "expense"
            category = categories[i % len(categories)]
            amount = 500 + (i * 10)

            success, _ = self.db.add_transaction(
                user_id, amount, category, trans_type, f"Transaction {i+1}"
            )
            self.assertTrue(success)

        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        # Verify all transactions were added
        transaction_count = self.db.get_transaction_count(user_id)
        self.assertEqual(transaction_count, 550)

        # Test retrieval performance
        transactions = self.db.get_transactions(user_id, limit=100)
        self.assertEqual(len(transactions), 100)

        print(f"   ✅ Added 550 transactions in {duration:.2f} seconds")
        print(f"   ✅ Average: {duration/550*1000:.2f}ms per transaction")
        print(f"   ✅ Database can handle 500+ records safely")

    def test_multiple_users(self):
        """Test handling multiple users simultaneously."""

        # Create multiple users
        users = []
        for i in range(5):
            username = f"user{i+1}"
            success, _ = self.db.create_user(username, "password123")
            self.assertTrue(success)

            success, user_id = self.db.verify_user(username, "password123")
            self.assertTrue(success)
            users.append(user_id)

        # Add transactions for each user
        for user_id in users:
            self.db.add_transaction(user_id, 50000, "Salary", "income", "Income")
            self.db.add_transaction(user_id, 20000, "Expenses", "expense", "Expenses")

        # Verify isolation between users
        for user_id in users:
            transactions = self.db.get_transactions(user_id)
            self.assertEqual(len(transactions), 2)

            balance = self.db.get_total_balance(user_id)
            self.assertEqual(balance, 30000)

        print(f"\n✅ Multi-User Test: 5 users with isolated data verified")


if __name__ == '__main__':
    unittest.main(verbosity=2)
