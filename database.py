"""
Database Module for AstraFin Personal Finance Manager
Implements SQLite backend with secure password hashing and transaction management.
"""

import sqlite3
import os
from datetime import datetime
from typing import Optional, List, Dict, Tuple
from passlib.hash import bcrypt
from contextlib import contextmanager


class DatabaseManager:
    """
    Manages all database operations for AstraFin including:
    - User authentication with secure password hashing
    - Transaction CRUD operations
    - Monthly data aggregation and analytics
    """

    def __init__(self, db_path: str = None):
        """Initialize database manager with specified database path."""
        if db_path is None:
            # Use user's home directory for database (always has write permissions)
            user_home = os.path.expanduser("~")
            db_dir = os.path.join(user_home, ".astrafin")
            os.makedirs(db_dir, exist_ok=True)
            self.db_path = os.path.join(db_dir, "z")
        else:
            self.db_path = db_path

        self._initialize_database()

    @contextmanager
    def _get_connection(self):
        """Context manager for database connections."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    def _initialize_database(self):
        """Create database tables if they don't exist."""
        with self._get_connection() as conn:
            cursor = conn.cursor()

            # Users table with secure password storage
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    email TEXT UNIQUE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_login TIMESTAMP
                )
            """)

            # Transactions table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    amount REAL NOT NULL,
                    category TEXT NOT NULL,
                    transaction_type TEXT NOT NULL CHECK(transaction_type IN ('income', 'expense')),
                    description TEXT,
                    date DATE NOT NULL,
                    time TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
                )
            """)

            # Create indexes for performance
            cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_transactions_user_date 
                ON transactions(user_id, date)
            """)

            cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_transactions_category 
                ON transactions(user_id, category)
            """)

    # ==================== USER MANAGEMENT ====================

    def create_user(self, username: str, password: str, email: Optional[str] = None) -> Tuple[bool, str]:
        """
        Create a new user with hashed password.

        Args:
            username: Unique username
            password: Plain text password (will be hashed)
            email: Optional email address

        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            # Validate input
            if not username or len(username) < 3:
                return False, "Username must be at least 3 characters long"

            if not password or len(password) < 6:
                return False, "Password must be at least 6 characters long"

            # Hash the password using bcrypt
            password_hash = bcrypt.hash(password)

            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO users (username, password_hash, email)
                    VALUES (?, ?, ?)
                """, (username, password_hash, email))

            return True, "User created successfully"

        except sqlite3.IntegrityError:
            return False, "Username or email already exists"
        except Exception as e:
            return False, f"Error creating user: {str(e)}"

    def verify_user(self, username: str, password: str) -> Tuple[bool, Optional[int]]:
        """
        Verify user credentials and return user_id if successful.

        Args:
            username: Username to verify
            password: Plain text password to verify

        Returns:
            Tuple of (success: bool, user_id: Optional[int])
        """
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT user_id, password_hash FROM users WHERE username = ?
                """, (username,))

                result = cursor.fetchone()

                if not result:
                    return False, None

                user_id, password_hash = result

                # Verify password using bcrypt
                if bcrypt.verify(password, password_hash):
                    # Update last login
                    cursor.execute("""
                        UPDATE users SET last_login = CURRENT_TIMESTAMP 
                        WHERE user_id = ?
                    """, (user_id,))
                    return True, user_id
                else:
                    return False, None

        except Exception as e:
            print(f"Error verifying user: {e}")
            return False, None

    def get_user_info(self, user_id: int) -> Optional[Dict]:
        """Get user information by user_id."""
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT user_id, username, email, created_at, last_login
                    FROM users WHERE user_id = ?
                """, (user_id,))

                row = cursor.fetchone()
                if row:
                    return dict(row)
                return None

        except Exception as e:
            print(f"Error getting user info: {e}")
            return None

    # ==================== TRANSACTION MANAGEMENT ====================

    def add_transaction(self, user_id: int, amount: float, category: str,
                       transaction_type: str, description: str = "",
                       date: Optional[str] = None, time: Optional[str] = None) -> Tuple[bool, str]:
        """
        Add a new transaction.

        Args:
            user_id: User ID
            amount: Transaction amount (positive number)
            category: Transaction category
            transaction_type: 'income' or 'expense'
            description: Optional description
            date: Transaction date (YYYY-MM-DD format), defaults to today
            time: Transaction time (HH:MM:SS format), defaults to current time

        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            # Validate input
            if amount <= 0:
                return False, "Amount must be positive"

            if transaction_type not in ['income', 'expense']:
                return False, "Transaction type must be 'income' or 'expense'"

            if not date:
                date = datetime.now().strftime('%Y-%m-%d')

            if not time:
                time = datetime.now().strftime('%H:%M:%S')

            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO transactions 
                    (user_id, amount, category, transaction_type, description, date, time)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (user_id, amount, category, transaction_type, description, date, time))

            return True, "Transaction added successfully"

        except Exception as e:
            return False, f"Error adding transaction: {str(e)}"

    def get_transactions(self, user_id: int, limit: Optional[int] = None,
                        start_date: Optional[str] = None,
                        end_date: Optional[str] = None) -> List[Dict]:
        """
        Get transactions for a user with optional filters.

        Args:
            user_id: User ID
            limit: Maximum number of transactions to return
            start_date: Filter by start date (YYYY-MM-DD)
            end_date: Filter by end date (YYYY-MM-DD)

        Returns:
            List of transaction dictionaries
        """
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()

                query = """
                    SELECT transaction_id, amount, category, transaction_type, 
                           description, date, time, created_at
                    FROM transactions 
                    WHERE user_id = ?
                """
                params = [user_id]

                if start_date:
                    query += " AND date >= ?"
                    params.append(start_date)

                if end_date:
                    query += " AND date <= ?"
                    params.append(end_date)

                query += " ORDER BY date DESC, created_at DESC"

                if limit:
                    query += " LIMIT ?"
                    params.append(limit)

                cursor.execute(query, params)

                return [dict(row) for row in cursor.fetchall()]

        except Exception as e:
            print(f"Error getting transactions: {e}")
            return []

    def update_transaction(self, transaction_id: int, user_id: int,
                          amount: Optional[float] = None,
                          category: Optional[str] = None,
                          transaction_type: Optional[str] = None,
                          description: Optional[str] = None,
                          date: Optional[str] = None) -> Tuple[bool, str]:
        """Update an existing transaction."""
        try:
            updates = []
            params = []

            if amount is not None:
                if amount <= 0:
                    return False, "Amount must be positive"
                updates.append("amount = ?")
                params.append(amount)

            if category is not None:
                updates.append("category = ?")
                params.append(category)

            if transaction_type is not None:
                if transaction_type not in ['income', 'expense']:
                    return False, "Invalid transaction type"
                updates.append("transaction_type = ?")
                params.append(transaction_type)

            if description is not None:
                updates.append("description = ?")
                params.append(description)

            if date is not None:
                updates.append("date = ?")
                params.append(date)

            if not updates:
                return False, "No fields to update"

            params.extend([transaction_id, user_id])

            with self._get_connection() as conn:
                cursor = conn.cursor()
                query = f"""
                    UPDATE transactions 
                    SET {', '.join(updates)}
                    WHERE transaction_id = ? AND user_id = ?
                """
                cursor.execute(query, params)

                if cursor.rowcount == 0:
                    return False, "Transaction not found"

            return True, "Transaction updated successfully"

        except Exception as e:
            return False, f"Error updating transaction: {str(e)}"

    def delete_transaction(self, transaction_id: int, user_id: int) -> Tuple[bool, str]:
        """Delete a transaction."""
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    DELETE FROM transactions 
                    WHERE transaction_id = ? AND user_id = ?
                """, (transaction_id, user_id))

                if cursor.rowcount == 0:
                    return False, "Transaction not found"

            return True, "Transaction deleted successfully"

        except Exception as e:
            return False, f"Error deleting transaction: {str(e)}"

    # ==================== ANALYTICS & AGGREGATION ====================

    def get_monthly_summary(self, user_id: int, year: Optional[int] = None,
                           month: Optional[int] = None) -> Dict:
        """
        Get monthly financial summary including income, expenses, and balance.

        Args:
            user_id: User ID
            year: Year (defaults to current year)
            month: Month (defaults to current month)

        Returns:
            Dictionary with financial summary
        """
        try:
            if not year:
                year = datetime.now().year
            if not month:
                month = datetime.now().month

            start_date = f"{year}-{month:02d}-01"

            # Calculate last day of month
            if month == 12:
                end_date = f"{year}-12-31"
            else:
                next_month = datetime(year, month + 1, 1) if month < 12 else datetime(year + 1, 1, 1)
                from datetime import timedelta
                last_day = (next_month - timedelta(days=1)).day
                end_date = f"{year}-{month:02d}-{last_day:02d}"

            with self._get_connection() as conn:
                cursor = conn.cursor()

                # Get total income
                cursor.execute("""
                    SELECT COALESCE(SUM(amount), 0) as total_income
                    FROM transactions
                    WHERE user_id = ? AND transaction_type = 'income'
                    AND date BETWEEN ? AND ?
                """, (user_id, start_date, end_date))
                total_income = cursor.fetchone()['total_income']

                # Get total expenses
                cursor.execute("""
                    SELECT COALESCE(SUM(amount), 0) as total_expense
                    FROM transactions
                    WHERE user_id = ? AND transaction_type = 'expense'
                    AND date BETWEEN ? AND ?
                """, (user_id, start_date, end_date))
                total_expense = cursor.fetchone()['total_expense']

                # Get expenses by category
                cursor.execute("""
                    SELECT category, SUM(amount) as total
                    FROM transactions
                    WHERE user_id = ? AND transaction_type = 'expense'
                    AND date BETWEEN ? AND ?
                    GROUP BY category
                    ORDER BY total DESC
                """, (user_id, start_date, end_date))
                expenses_by_category = [dict(row) for row in cursor.fetchall()]

                # Get income by category
                cursor.execute("""
                    SELECT category, SUM(amount) as total
                    FROM transactions
                    WHERE user_id = ? AND transaction_type = 'income'
                    AND date BETWEEN ? AND ?
                    GROUP BY category
                    ORDER BY total DESC
                """, (user_id, start_date, end_date))
                income_by_category = [dict(row) for row in cursor.fetchall()]

                return {
                    'year': year,
                    'month': month,
                    'total_income': float(total_income),
                    'total_expense': float(total_expense),
                    'net_balance': float(total_income - total_expense),
                    'expenses_by_category': expenses_by_category,
                    'income_by_category': income_by_category
                }

        except Exception as e:
            print(f"Error getting monthly summary: {e}")
            return {
                'year': year or datetime.now().year,
                'month': month or datetime.now().month,
                'total_income': 0.0,
                'total_expense': 0.0,
                'net_balance': 0.0,
                'expenses_by_category': [],
                'income_by_category': []
            }

    def get_category_totals(self, user_id: int, transaction_type: str = 'expense',
                           start_date: Optional[str] = None,
                           end_date: Optional[str] = None) -> List[Dict]:
        """Get total amounts grouped by category."""
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()

                query = """
                    SELECT category, SUM(amount) as total, COUNT(*) as count
                    FROM transactions
                    WHERE user_id = ? AND transaction_type = ?
                """
                params = [user_id, transaction_type]

                if start_date:
                    query += " AND date >= ?"
                    params.append(start_date)

                if end_date:
                    query += " AND date <= ?"
                    params.append(end_date)

                query += " GROUP BY category ORDER BY total DESC"

                cursor.execute(query, params)
                return [dict(row) for row in cursor.fetchall()]

        except Exception as e:
            print(f"Error getting category totals: {e}")
            return []

    def get_total_balance(self, user_id: int) -> float:
        """Get total balance (all income - all expenses)."""
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()

                cursor.execute("""
                    SELECT 
                        COALESCE(SUM(CASE WHEN transaction_type = 'income' THEN amount ELSE 0 END), 0) -
                        COALESCE(SUM(CASE WHEN transaction_type = 'expense' THEN amount ELSE 0 END), 0) as balance
                    FROM transactions
                    WHERE user_id = ?
                """, (user_id,))

                result = cursor.fetchone()
                return float(result['balance'])

        except Exception as e:
            print(f"Error getting total balance: {e}")
            return 0.0

    # ==================== UTILITY METHODS ====================

    def clear_all_data(self):
        """Clear all data from database (for testing)."""
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM transactions")
                cursor.execute("DELETE FROM users")
            return True
        except Exception as e:
            print(f"Error clearing data: {e}")
            return False

    def get_user_count(self) -> int:
        """Get total number of users."""
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT COUNT(*) as count FROM users")
                return cursor.fetchone()['count']
        except Exception as e:
            print(f"Error getting user count: {e}")
            return 0

    def get_transaction_count(self, user_id: int) -> int:
        """Get total number of transactions for a user."""
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT COUNT(*) as count FROM transactions WHERE user_id = ?", (user_id,))
                return cursor.fetchone()['count']
        except Exception as e:
            print(f"Error getting transaction count: {e}")
            return 0

    def get_unique_categories(self, user_id: int, transaction_type: Optional[str] = None) -> List[str]:
        """
        Get list of unique categories for a user.

        Args:
            user_id: User ID
            transaction_type: Optional filter by 'income' or 'expense'

        Returns:
            List of unique category names
        """
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()

                if transaction_type:
                    cursor.execute("""
                        SELECT DISTINCT category 
                        FROM transactions 
                        WHERE user_id = ? AND transaction_type = ?
                        ORDER BY category
                    """, (user_id, transaction_type))
                else:
                    cursor.execute("""
                        SELECT DISTINCT category 
                        FROM transactions 
                        WHERE user_id = ?
                        ORDER BY category
                    """, (user_id,))

                return [row['category'] for row in cursor.fetchall()]
        except Exception as e:
            print(f"Error getting unique categories: {e}")
            return []


# Singleton instance
_db_instance = None


def get_database(db_path: str = None) -> DatabaseManager:
    """Get singleton database manager instance."""
    global _db_instance
    if _db_instance is None:
        _db_instance = DatabaseManager(db_path)
    return _db_instance
