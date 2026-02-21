"""
Unit tests for Database Module
Tests all CRUD operations, authentication, and data aggregation.
"""

import unittest
import os
import sys
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from database import DatabaseManager


class TestDatabaseManager(unittest.TestCase):
    """Test suite for DatabaseManager class."""

    def setUp(self):
        """Set up test database before each test."""
        self.test_db = "test_astrafin.db"
        self.db = DatabaseManager(self.test_db)

    def tearDown(self):
        """Clean up test database after each test."""
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    # ==================== USER MANAGEMENT TESTS ====================

    def test_create_user_success(self):
        """Test successful user creation."""
        success, message = self.db.create_user("testuser", "password123", "test@example.com")
        self.assertTrue(success)
        self.assertEqual(message, "User created successfully")

    def test_create_user_duplicate(self):
        """Test creating duplicate user fails."""
        self.db.create_user("testuser", "password123")
        success, message = self.db.create_user("testuser", "newpassword")
        self.assertFalse(success)
        self.assertIn("already exists", message)

    def test_create_user_short_username(self):
        """Test creating user with short username fails."""
        success, message = self.db.create_user("ab", "password123")
        self.assertFalse(success)
        self.assertIn("at least 3 characters", message)

    def test_create_user_short_password(self):
        """Test creating user with short password fails."""
        success, message = self.db.create_user("testuser", "pass")
        self.assertFalse(success)
        self.assertIn("at least 6 characters", message)

    def test_verify_user_success(self):
        """Test successful user verification."""
        self.db.create_user("testuser", "password123")
        success, user_id = self.db.verify_user("testuser", "password123")
        self.assertTrue(success)
        self.assertIsNotNone(user_id)

    def test_verify_user_wrong_password(self):
        """Test verification with wrong password fails."""
        self.db.create_user("testuser", "password123")
        success, user_id = self.db.verify_user("testuser", "wrongpassword")
        self.assertFalse(success)
        self.assertIsNone(user_id)

    def test_verify_user_nonexistent(self):
        """Test verification of non-existent user fails."""
        success, user_id = self.db.verify_user("nonexistent", "password123")
        self.assertFalse(success)
        self.assertIsNone(user_id)

    def test_get_user_info(self):
        """Test getting user information."""
        self.db.create_user("testuser", "password123", "test@example.com")
        success, user_id = self.db.verify_user("testuser", "password123")

        user_info = self.db.get_user_info(user_id)
        self.assertIsNotNone(user_info)
        self.assertEqual(user_info['username'], "testuser")
        self.assertEqual(user_info['email'], "test@example.com")

    # ==================== TRANSACTION TESTS ====================

    def test_add_transaction_success(self):
        """Test adding transaction successfully."""
        self.db.create_user("testuser", "password123")
        success, user_id = self.db.verify_user("testuser", "password123")

        success, message = self.db.add_transaction(
            user_id, 5000.0, "Salary", "income", "Monthly salary"
        )
        self.assertTrue(success)
        self.assertEqual(message, "Transaction added successfully")

    def test_add_transaction_negative_amount(self):
        """Test adding transaction with negative amount fails."""
        self.db.create_user("testuser", "password123")
        success, user_id = self.db.verify_user("testuser", "password123")

        success, message = self.db.add_transaction(
            user_id, -100.0, "Test", "expense", "Test"
        )
        self.assertFalse(success)
        self.assertIn("must be positive", message)

    def test_add_transaction_invalid_type(self):
        """Test adding transaction with invalid type fails."""
        self.db.create_user("testuser", "password123")
        success, user_id = self.db.verify_user("testuser", "password123")

        success, message = self.db.add_transaction(
            user_id, 100.0, "Test", "invalid_type", "Test"
        )
        self.assertFalse(success)

    def test_get_transactions(self):
        """Test retrieving transactions."""
        self.db.create_user("testuser", "password123")
        success, user_id = self.db.verify_user("testuser", "password123")

        # Add multiple transactions
        self.db.add_transaction(user_id, 5000.0, "Salary", "income", "Monthly salary")
        self.db.add_transaction(user_id, 1000.0, "Groceries", "expense", "Monthly groceries")
        self.db.add_transaction(user_id, 500.0, "Entertainment", "expense", "Movies")

        transactions = self.db.get_transactions(user_id)
        self.assertEqual(len(transactions), 3)

    def test_get_transactions_with_limit(self):
        """Test retrieving transactions with limit."""
        self.db.create_user("testuser", "password123")
        success, user_id = self.db.verify_user("testuser", "password123")

        # Add multiple transactions
        for i in range(10):
            self.db.add_transaction(user_id, 100.0, f"Category{i}", "expense", f"Test {i}")

        transactions = self.db.get_transactions(user_id, limit=5)
        self.assertEqual(len(transactions), 5)

    def test_update_transaction(self):
        """Test updating a transaction."""
        self.db.create_user("testuser", "password123")
        success, user_id = self.db.verify_user("testuser", "password123")

        # Add transaction
        self.db.add_transaction(user_id, 1000.0, "Groceries", "expense", "Shopping")
        transactions = self.db.get_transactions(user_id)
        trans_id = transactions[0]['transaction_id']

        # Update transaction
        success, message = self.db.update_transaction(
            trans_id, user_id, amount=1500.0, description="Updated shopping"
        )
        self.assertTrue(success)

        # Verify update
        transactions = self.db.get_transactions(user_id)
        self.assertEqual(transactions[0]['amount'], 1500.0)
        self.assertEqual(transactions[0]['description'], "Updated shopping")

    def test_delete_transaction(self):
        """Test deleting a transaction."""
        self.db.create_user("testuser", "password123")
        success, user_id = self.db.verify_user("testuser", "password123")

        # Add transaction
        self.db.add_transaction(user_id, 1000.0, "Groceries", "expense", "Shopping")
        transactions = self.db.get_transactions(user_id)
        trans_id = transactions[0]['transaction_id']

        # Delete transaction
        success, message = self.db.delete_transaction(trans_id, user_id)
        self.assertTrue(success)

        # Verify deletion
        transactions = self.db.get_transactions(user_id)
        self.assertEqual(len(transactions), 0)

    # ==================== ANALYTICS TESTS ====================

    def test_get_monthly_summary(self):
        """Test getting monthly summary."""
        self.db.create_user("testuser", "password123")
        success, user_id = self.db.verify_user("testuser", "password123")

        # Add transactions
        now = datetime.now()
        self.db.add_transaction(user_id, 50000.0, "Salary", "income", "Monthly salary")
        self.db.add_transaction(user_id, 15000.0, "Rent", "expense", "House rent")
        self.db.add_transaction(user_id, 5000.0, "Groceries", "expense", "Monthly groceries")

        summary = self.db.get_monthly_summary(user_id, now.year, now.month)

        self.assertEqual(summary['total_income'], 50000.0)
        self.assertEqual(summary['total_expense'], 20000.0)
        self.assertEqual(summary['net_balance'], 30000.0)
        self.assertTrue(len(summary['expenses_by_category']) > 0)

    def test_get_category_totals(self):
        """Test getting category totals."""
        self.db.create_user("testuser", "password123")
        success, user_id = self.db.verify_user("testuser", "password123")

        # Add transactions
        self.db.add_transaction(user_id, 5000.0, "Groceries", "expense", "Week 1")
        self.db.add_transaction(user_id, 3000.0, "Groceries", "expense", "Week 2")
        self.db.add_transaction(user_id, 2000.0, "Entertainment", "expense", "Movies")

        categories = self.db.get_category_totals(user_id, "expense")

        groceries = [cat for cat in categories if cat['category'] == 'Groceries'][0]
        self.assertEqual(groceries['total'], 8000.0)
        self.assertEqual(groceries['count'], 2)

    def test_get_total_balance(self):
        """Test getting total balance."""
        self.db.create_user("testuser", "password123")
        success, user_id = self.db.verify_user("testuser", "password123")

        # Add transactions
        self.db.add_transaction(user_id, 50000.0, "Salary", "income", "Income")
        self.db.add_transaction(user_id, 20000.0, "Expenses", "expense", "Expenses")

        balance = self.db.get_total_balance(user_id)
        self.assertEqual(balance, 30000.0)

    def test_get_unique_categories(self):
        """Test getting unique categories."""
        self.db.create_user("testuser", "password123")
        success, user_id = self.db.verify_user("testuser", "password123")

        # Add transactions with different categories
        self.db.add_transaction(user_id, 1000.0, "Groceries", "expense", "Food")
        self.db.add_transaction(user_id, 2000.0, "Groceries", "expense", "More food")
        self.db.add_transaction(user_id, 500.0, "Entertainment", "expense", "Movies")

        categories = self.db.get_unique_categories(user_id)
        self.assertIn("Groceries", categories)
        self.assertIn("Entertainment", categories)
        self.assertEqual(len(categories), 2)


if __name__ == '__main__':
    unittest.main()
