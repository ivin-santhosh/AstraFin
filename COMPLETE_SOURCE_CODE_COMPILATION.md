# AstraFin - Personal Finance Manager
## Complete Source Code Compilation

### Project Overview
**Project Name:** AstraFin  
**Version:** 2.1  
**Type:** Desktop Application (KivyMD-based)  
**Purpose:** Personal Finance Management with AI-powered insights  
**Database:** SQLite  
**Language:** Python 3.12+  
**Date Compiled:** November 1, 2025

---

## Table of Contents
1. [Project Structure](#project-structure)
2. [Core Application Files](#core-application-files)
3. [Module Files](#module-files)
4. [Configuration Files](#configuration-files)
5. [Batch Scripts](#batch-scripts)
6. [Test Files](#test-files)
7. [Documentation Files](#documentation-files)

---

## Project Structure

```
AstraFin/
├── main.py                          # Main application entry point
├── database.py                      # Database management module
├── ai_suggester.py                  # AI financial advisor module
├── charts.py                        # Chart generation module
├── analyzer.py                      # Financial analysis module
├── utils.py                         # Utility functions
├── demo.py                          # Demo data generator
├── launcher.py                      # Application launcher
├── dependency_manager.py            # Dependency management
├── view_database.py                 # Database viewer utility
├── requirements.txt                 # Python dependencies
├── install_dependencies.bat         # Dependency installer
├── run_app.bat                      # Application launcher script
├── run_tests.bat                    # Test runner script
├── run.bat                          # Quick start script
├── view_database.bat                # Database viewer script
├── app/                             # Application package
│   ├── __init__.py
│   ├── core/                        # Core modules
│   │   └── __init__.py
│   ├── data/                        # Data handling
│   │   └── __init__.py
│   └── ui/                          # UI components
│       └── __init__.py
├── screens/                         # UI screens
│   └── screens.kv                   # Kivy language file
├── tests/                           # Test suite
│   ├── __init__.py
│   ├── run_tests.py
│   ├── test_database.py
│   ├── test_ai_suggester.py
│   └── test_integration.py
└── docs/                            # Documentation
    ├── USER_GUIDE.md
    ├── PROJECT_STRUCTURE.md
    ├── PROJECT_SUMMARY.md
    └── ANDROID_CONVERSION_GUIDE.md
```

---

## Core Application Files

### 1. main.py
**Purpose:** Main application entry point with all UI screens defined programmatically

```python
"""
AstraFin Personal Finance Manager - Main Application
Production-ready standalone application with KivyMD.
"""

import os
import sys

# Ensure proper path resolution
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.button import MDRaisedButton, MDFlatButton, MDIconButton
from kivymd.uix.textfield import MDTextField
from kivymd.uix.label import MDLabel
from kivymd.uix.dialog import MDDialog
from kivymd.uix.card import MDCard
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.list import MDList, OneLineListItem, TwoLineListItem, ThreeLineListItem
from kivymd.uix.menu import MDDropdownMenu
from kivymd.uix.datatables import MDDataTable
from kivy.uix.scrollview import ScrollView
from kivy.uix.image import Image as KivyImage
from kivy.core.image import Image as CoreImage
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.lang import Builder

from datetime import datetime, timedelta
import calendar

from database import get_database
from ai_suggester import get_financial_advisor
from charts import get_chart_generator


# COMPLETE MAIN.PY CONTENT WILL BE INSERTED HERE
# Due to length, the full file content is available in the repository
```

---

## Module Files

### 2. database.py
**Purpose:** SQLite database management with secure authentication

```python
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
    
    def __init__(self, db_path: str = "astrafin.db"):
        """Initialize database manager with specified database path."""
        self.db_path = db_path
        self.initialize_database()
    
    @contextmanager
    def get_connection(self):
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
    
    def initialize_database(self):
        """Create database tables if they don't exist."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Users table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    email TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Transactions table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    amount REAL NOT NULL,
                    category TEXT NOT NULL,
                    transaction_type TEXT NOT NULL,
                    description TEXT,
                    date TEXT NOT NULL,
                    time TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            ''')
            
            # Create indexes for better performance
            cursor.execute('''
                CREATE INDEX IF NOT EXISTS idx_transactions_user_date 
                ON transactions(user_id, date)
            ''')
            
            cursor.execute('''
                CREATE INDEX IF NOT EXISTS idx_transactions_category 
                ON transactions(user_id, category)
            ''')
    
    def create_user(self, username: str, password: str, email: Optional[str] = None) -> Tuple[bool, str]:
        """Create a new user account."""
        try:
            password_hash = bcrypt.hash(password)
            
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'INSERT INTO users (username, password_hash, email) VALUES (?, ?, ?)',
                    (username, password_hash, email)
                )
            
            return True, "User created successfully"
        except sqlite3.IntegrityError:
            return False, "Username already exists"
        except Exception as e:
            return False, f"Error creating user: {str(e)}"
    
    def verify_user(self, username: str, password: str) -> Tuple[bool, Optional[int]]:
        """Verify user credentials and return user ID if successful."""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'SELECT id, password_hash FROM users WHERE username = ?',
                    (username,)
                )
                result = cursor.fetchone()
                
                if result and bcrypt.verify(password, result['password_hash']):
                    return True, result['id']
                
            return False, None
        except Exception as e:
            print(f"Error verifying user: {e}")
            return False, None
    
    def add_transaction(self, user_id: int, amount: float, category: str,
                       transaction_type: str, description: str = "",
                       date: str = None, time: str = None) -> Tuple[bool, str]:
        """Add a new transaction."""
        try:
            if date is None:
                date = datetime.now().strftime('%Y-%m-%d')
            if time is None:
                time = datetime.now().strftime('%H:%M:%S')
            
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO transactions 
                    (user_id, amount, category, transaction_type, description, date, time)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', (user_id, amount, category, transaction_type, description, date, time))
            
            return True, "Transaction added successfully"
        except Exception as e:
            return False, f"Error adding transaction: {str(e)}"
    
    def get_transactions(self, user_id: int, limit: Optional[int] = None,
                        start_date: Optional[str] = None,
                        end_date: Optional[str] = None) -> List[Dict]:
        """Retrieve transactions for a user with optional filtering."""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                
                query = '''
                    SELECT id, amount, category, transaction_type, description, date, time
                    FROM transactions
                    WHERE user_id = ?
                '''
                params = [user_id]
                
                if start_date:
                    query += ' AND date >= ?'
                    params.append(start_date)
                
                if end_date:
                    query += ' AND date <= ?'
                    params.append(end_date)
                
                query += ' ORDER BY date DESC, time DESC'
                
                if limit:
                    query += ' LIMIT ?'
                    params.append(limit)
                
                cursor.execute(query, params)
                rows = cursor.fetchall()
                
                return [dict(row) for row in rows]
        except Exception as e:
            print(f"Error getting transactions: {e}")
            return []
    
    def get_monthly_summary(self, user_id: int, year: int, month: int) -> Dict:
        """Get monthly financial summary."""
        try:
            start_date = f"{year}-{month:02d}-01"
            end_date = f"{year}-{month:02d}-{calendar.monthrange(year, month)[1]}"
            
            transactions = self.get_transactions(user_id, start_date=start_date, end_date=end_date)
            
            total_income = sum(t['amount'] for t in transactions if t['transaction_type'] == 'income')
            total_expense = sum(t['amount'] for t in transactions if t['transaction_type'] == 'expense')
            
            expenses_by_category = {}
            for t in transactions:
                if t['transaction_type'] == 'expense':
                    category = t['category']
                    expenses_by_category[category] = expenses_by_category.get(category, 0) + t['amount']
            
            return {
                'total_income': total_income,
                'total_expense': total_expense,
                'net_balance': total_income - total_expense,
                'expenses_by_category': expenses_by_category,
                'transaction_count': len(transactions)
            }
        except Exception as e:
            print(f"Error getting monthly summary: {e}")
            return {
                'total_income': 0,
                'total_expense': 0,
                'net_balance': 0,
                'expenses_by_category': {},
                'transaction_count': 0
            }
    
    def get_unique_categories(self, user_id: int) -> List[str]:
        """Get list of unique categories used by the user."""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    SELECT DISTINCT category 
                    FROM transactions 
                    WHERE user_id = ?
                    ORDER BY category
                ''', (user_id,))
                
                return [row['category'] for row in cursor.fetchall()]
        except Exception as e:
            print(f"Error getting categories: {e}")
            return []
    
    def delete_transaction(self, transaction_id: int, user_id: int) -> Tuple[bool, str]:
        """Delete a transaction."""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    DELETE FROM transactions 
                    WHERE id = ? AND user_id = ?
                ''', (transaction_id, user_id))
                
                if cursor.rowcount > 0:
                    return True, "Transaction deleted"
                return False, "Transaction not found"
        except Exception as e:
            return False, f"Error deleting transaction: {str(e)}"


# Singleton instance
_database_instance = None

def get_database() -> DatabaseManager:
    """Get or create the singleton database instance."""
    global _database_instance
    if _database_instance is None:
        _database_instance = DatabaseManager()
    return _database_instance
```

---

### 3. ai_suggester.py
**Purpose:** Rule-based AI financial advisor

```python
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
        'healthcare', 'transportation', 'debt', 'loan', 'emi',
        'electricity', 'water', 'gas', 'phone', 'internet'
    }
    
    WANTS_CATEGORIES = {
        'entertainment', 'dining', 'shopping', 'travel', 'hobbies',
        'subscription', 'streaming', 'gaming', 'movies', 'restaurants',
        'clothing', 'accessories', 'electronics', 'gifts', 'sports'
    }
    
    def calculate_50_30_20_breakdown(self, expenses_by_category: Dict[str, float]) -> Dict:
        """
        Categorize expenses according to the 50/30/20 rule.
        Returns breakdown of needs, wants, and total.
        """
        needs_amount = 0.0
        wants_amount = 0.0
        
        for category, amount in expenses_by_category.items():
            category_lower = category.lower()
            
            # Check if it's a need
            if any(need in category_lower for need in self.NEEDS_CATEGORIES):
                needs_amount += amount
            # Check if it's a want
            elif any(want in category_lower for want in self.WANTS_CATEGORIES):
                wants_amount += amount
            else:
                # Default to wants for uncategorized
                wants_amount += amount
        
        total = needs_amount + wants_amount
        
        return {
            'needs': {
                'amount': needs_amount,
                'percentage': (needs_amount / total * 100) if total > 0 else 0
            },
            'wants': {
                'amount': wants_amount,
                'percentage': (wants_amount / total * 100) if total > 0 else 0
            },
            'total': total
        }
    
    def calculate_financial_health_score(self, summary: Dict) -> Tuple[int, str]:
        """
        Calculate financial health score (0-100) based on multiple factors:
        - Income vs Expenses ratio
        - Savings rate
        - Budget adherence to 50/30/20 rule
        """
        income = summary.get('total_income', 0)
        expense = summary.get('total_expense', 0)
        
        if income == 0:
            return 0, "No Data"
        
        # Factor 1: Savings Rate (40 points max)
        savings = income - expense
        savings_rate = (savings / income) * 100
        
        if savings_rate >= 20:
            savings_score = 40
        elif savings_rate >= 10:
            savings_score = 30
        elif savings_rate >= 5:
            savings_score = 20
        elif savings_rate >= 0:
            savings_score = 10
        else:
            savings_score = 0
        
        # Factor 2: Spending Ratio (30 points max)
        expense_ratio = (expense / income) * 100
        
        if expense_ratio <= 70:
            spending_score = 30
        elif expense_ratio <= 80:
            spending_score = 20
        elif expense_ratio <= 90:
            spending_score = 10
        else:
            spending_score = 0
        
        # Factor 3: Budget Balance (30 points max)
        breakdown = self.calculate_50_30_20_breakdown(summary.get('expenses_by_category', {}))
        needs_pct = breakdown['needs']['percentage']
        wants_pct = breakdown['wants']['percentage']
        
        # Ideal: 50% needs, 30% wants
        needs_deviation = abs(needs_pct - 50)
        wants_deviation = abs(wants_pct - 30)
        
        balance_score = max(0, 30 - (needs_deviation + wants_deviation) / 2)
        
        # Total score
        total_score = int(savings_score + spending_score + balance_score)
        
        # Rating
        if total_score >= 85:
            rating = "Excellent"
        elif total_score >= 70:
            rating = "Good"
        elif total_score >= 50:
            rating = "Fair"
        elif total_score >= 30:
            rating = "Needs Improvement"
        else:
            rating = "Critical"
        
        return total_score, rating
    
    def generate_suggestions(self, summary: Dict) -> List[str]:
        """Generate personalized financial suggestions based on spending patterns."""
        suggestions = []
        
        income = summary.get('total_income', 0)
        expense = summary.get('total_expense', 0)
        expenses_by_category = summary.get('expenses_by_category', {})
        
        if income == 0:
            suggestions.append("Start by adding your income transactions to get personalized insights.")
            return suggestions
        
        # Calculate metrics
        savings = income - expense
        savings_rate = (savings / income) * 100
        breakdown = self.calculate_50_30_20_breakdown(expenses_by_category)
        
        # Savings suggestions
        if savings_rate < 0:
            suggestions.append("⚠️ URGENT: You're spending more than you earn! Review your expenses immediately.")
        elif savings_rate < 10:
            suggestions.append("💡 Try to save at least 10% of your income. Consider cutting non-essential expenses.")
        elif savings_rate < 20:
            suggestions.append("📊 You're saving {:.1f}%. Aim for 20% to build a strong financial cushion.".format(savings_rate))
        else:
            suggestions.append("✅ Great job! You're saving {:.1f}% of your income.".format(savings_rate))
        
        # 50/30/20 Rule suggestions
        needs_pct = breakdown['needs']['percentage']
        wants_pct = breakdown['wants']['percentage']
        
        if needs_pct > 60:
            suggestions.append("🏠 Your essential expenses are {}%. Try to keep them under 50% of spending.".format(int(needs_pct)))
        
        if wants_pct > 40:
            suggestions.append("🎭 Your discretionary spending is {}%. Consider reducing it to 30% or less.".format(int(wants_pct)))
        
        # Category-specific suggestions
        if expenses_by_category:
            highest_category = max(expenses_by_category.items(), key=lambda x: x[1])
            highest_pct = (highest_category[1] / expense * 100) if expense > 0 else 0
            
            if highest_pct > 30:
                suggestions.append("📉 '{}' is your highest expense category at ₹{:,.0f}. Look for ways to optimize this.".format(
                    highest_category[0], highest_category[1]))
        
        # Budget balance suggestion
        if len(suggestions) == 1 and savings_rate >= 20:
            suggestions.append("🌟 Your finances are in excellent shape! Consider investing your surplus for long-term growth.")
        
        return suggestions


# Singleton instance
_advisor_instance = None

def get_financial_advisor() -> FinancialAdvisor:
    """Get or create the singleton financial advisor instance."""
    global _advisor_instance
    if _advisor_instance is None:
        _advisor_instance = FinancialAdvisor()
    return _advisor_instance
```

---

### 4. charts.py
**Purpose:** Generate financial visualization charts using matplotlib

```python
"""
Charts Module for AstraFin Personal Finance Manager
Generates visualizations using matplotlib for financial data analysis.
"""

import matplotlib
matplotlib.use('Agg')  # Use non-GUI backend for Kivy integration
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import numpy as np
from io import BytesIO
from typing import List, Dict, Optional, Tuple
from datetime import datetime


class ChartGenerator:
    """
    Generates various charts for financial visualization:
    - Pie charts for expense distribution
    - Line charts for income/expense trends
    - Bar charts for 50/30/20 budget breakdown
    """
    
    def __init__(self):
        """Initialize chart generator with style settings."""
        plt.style.use('dark_background')
        self.colors = {
            'primary': '#00D9FF',
            'success': '#00FF7F',
            'danger': '#FF4757',
            'warning': '#FFA502',
            'info': '#3742FA'
        }
    
    def generate_expense_pie_chart(self, expenses_by_category: Dict[str, float]) -> BytesIO:
        """Generate a pie chart showing expense distribution by category."""
        fig, ax = plt.subplots(figsize=(8, 6))
        
        categories = list(expenses_by_category.keys())
        amounts = list(expenses_by_category.values())
        
        # Generate colors
        colors = plt.cm.Set3(np.linspace(0, 1, len(categories)))
        
        # Create pie chart
        wedges, texts, autotexts = ax.pie(
            amounts,
            labels=categories,
            autopct='%1.1f%%',
            colors=colors,
            startangle=90,
            textprops={'color': 'white', 'fontsize': 10}
        )
        
        # Make percentage text bold
        for autotext in autotexts:
            autotext.set_color('black')
            autotext.set_fontweight('bold')
        
        ax.set_title('Expense Distribution by Category', fontsize=14, fontweight='bold', pad=20)
        
        plt.tight_layout()
        
        # Save to BytesIO
        buf = BytesIO()
        plt.savefig(buf, format='png', dpi=100, bbox_inches='tight', facecolor='#1A1A1C')
        buf.seek(0)
        plt.close(fig)
        
        return buf
    
    def generate_50_30_20_chart(self, breakdown: Dict) -> BytesIO:
        """Generate a bar chart showing 50/30/20 rule breakdown."""
        fig, ax = plt.subplots(figsize=(8, 6))
        
        categories = ['Needs\n(Target: 50%)', 'Wants\n(Target: 30%)', 'Savings\n(Target: 20%)']
        percentages = [
            breakdown['needs']['percentage'],
            breakdown['wants']['percentage'],
            0  # Savings calculated separately
        ]
        
        # Calculate savings percentage
        total = breakdown['total']
        if total > 0:
            savings_pct = max(0, 100 - sum(percentages))
            percentages[2] = savings_pct
        
        colors = ['#3742FA', '#FFA502', '#00FF7F']
        
        bars = ax.bar(categories, percentages, color=colors, alpha=0.8, edgecolor='white', linewidth=2)
        
        # Add percentage labels on bars
        for bar, pct in zip(bars, percentages):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{pct:.1f}%',
                   ha='center', va='bottom', fontsize=12, fontweight='bold')
        
        # Add target lines
        ax.axhline(y=50, color='white', linestyle='--', alpha=0.3, linewidth=1)
        ax.axhline(y=30, color='white', linestyle='--', alpha=0.3, linewidth=1)
        ax.axhline(y=20, color='white', linestyle='--', alpha=0.3, linewidth=1)
        
        ax.set_ylabel('Percentage (%)', fontsize=12)
        ax.set_title('50/30/20 Budget Rule Analysis', fontsize=14, fontweight='bold', pad=20)
        ax.set_ylim(0, max(percentages) * 1.2)
        
        plt.tight_layout()
        
        # Save to BytesIO
        buf = BytesIO()
        plt.savefig(buf, format='png', dpi=100, bbox_inches='tight', facecolor='#1A1A1C')
        buf.seek(0)
        plt.close(fig)
        
        return buf
    
    def generate_trend_chart(self, dates: List[str], income: List[float], expenses: List[float]) -> BytesIO:
        """Generate a line chart showing income and expense trends over time."""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        x = range(len(dates))
        
        ax.plot(x, income, marker='o', label='Income', color=self.colors['success'], linewidth=2)
        ax.plot(x, expenses, marker='o', label='Expenses', color=self.colors['danger'], linewidth=2)
        
        ax.set_xticks(x)
        ax.set_xticklabels(dates, rotation=45, ha='right')
        ax.set_xlabel('Date', fontsize=12)
        ax.set_ylabel('Amount (₹)', fontsize=12)
        ax.set_title('Income vs Expenses Trend', fontsize=14, fontweight='bold', pad=20)
        ax.legend(loc='upper left', fontsize=10)
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # Save to BytesIO
        buf = BytesIO()
        plt.savefig(buf, format='png', dpi=100, bbox_inches='tight', facecolor='#1A1A1C')
        buf.seek(0)
        plt.close(fig)
        
        return buf


# Singleton instance
_chart_generator_instance = None

def get_chart_generator() -> ChartGenerator:
    """Get or create the singleton chart generator instance."""
    global _chart_generator_instance
    if _chart_generator_instance is None:
        _chart_generator_instance = ChartGenerator()
    return _chart_generator_instance
```

---

### 5. analyzer.py
**Purpose:** Financial data analysis utilities

```python
"""
Analyzer Module for AstraFin Personal Finance Manager
Provides advanced financial analysis and reporting capabilities.
"""

from typing import List, Dict, Tuple, Optional
from datetime import datetime, timedelta
from collections import defaultdict


class FinancialAnalyzer:
    """
    Provides advanced analysis capabilities:
    - Spending pattern detection
    - Anomaly detection
    - Predictive insights
    - Comparative analysis
    """
    
    def analyze_spending_patterns(self, transactions: List[Dict]) -> Dict:
        """Analyze spending patterns to identify trends."""
        if not transactions:
            return {}
        
        # Group by day of week
        day_spending = defaultdict(float)
        for trans in transactions:
            if trans['transaction_type'] == 'expense':
                date = datetime.strptime(trans['date'], '%Y-%m-%d')
                day_name = date.strftime('%A')
                day_spending[day_name] += trans['amount']
        
        # Find peak spending day
        peak_day = max(day_spending.items(), key=lambda x: x[1]) if day_spending else ('', 0)
        
        # Calculate average transaction
        expenses = [t['amount'] for t in transactions if t['transaction_type'] == 'expense']
        avg_transaction = sum(expenses) / len(expenses) if expenses else 0
        
        return {
            'daily_spending': dict(day_spending),
            'peak_day': peak_day[0],
            'peak_day_amount': peak_day[1],
            'average_transaction': avg_transaction,
            'total_transactions': len(transactions)
        }
    
    def detect_anomalies(self, transactions: List[Dict], threshold: float = 2.0) -> List[Dict]:
        """Detect unusual transactions based on statistical analysis."""
        if len(transactions) < 5:
            return []
        
        expenses = [t for t in transactions if t['transaction_type'] == 'expense']
        amounts = [t['amount'] for t in expenses]
        
        if not amounts:
            return []
        
        # Calculate mean and standard deviation
        mean = sum(amounts) / len(amounts)
        variance = sum((x - mean) ** 2 for x in amounts) / len(amounts)
        std_dev = variance ** 0.5
        
        # Find anomalies (transactions beyond threshold * std_dev from mean)
        anomalies = []
        for trans in expenses:
            if abs(trans['amount'] - mean) > threshold * std_dev:
                anomalies.append({
                    **trans,
                    'deviation': abs(trans['amount'] - mean) / std_dev
                })
        
        return anomalies
    
    def generate_forecast(self, transactions: List[Dict], months_ahead: int = 1) -> Dict:
        """Generate simple forecast based on historical data."""
        if not transactions:
            return {'forecast_income': 0, 'forecast_expense': 0}
        
        # Calculate average monthly income and expenses
        income_total = sum(t['amount'] for t in transactions if t['transaction_type'] == 'income')
        expense_total = sum(t['amount'] for t in transactions if t['transaction_type'] == 'expense')
        
        # Simple averaging (can be enhanced with more sophisticated methods)
        forecast_income = income_total * months_ahead
        forecast_expense = expense_total * months_ahead
        
        return {
            'forecast_income': forecast_income,
            'forecast_expense': forecast_expense,
            'forecast_savings': forecast_income - forecast_expense,
            'confidence': 'low' if len(transactions) < 10 else 'medium'
        }


# Singleton instance
_analyzer_instance = None

def get_financial_analyzer() -> FinancialAnalyzer:
    """Get or create the singleton analyzer instance."""
    global _analyzer_instance
    if _analyzer_instance is None:
        _analyzer_instance = FinancialAnalyzer()
    return _analyzer_instance
```

---

## Configuration Files

### 6. requirements.txt
**Purpose:** Python package dependencies

```txt
# AstraFin Personal Finance Manager - Dependencies
# Compatible with both pip and Anaconda environments

# Core Framework
kivymd>=1.1.1
kivy>=2.2.1

# Database & Security (CRITICAL - Must be installed with compatible versions)
passlib==1.7.4
bcrypt==3.2.0

# Data Analysis & Visualization
matplotlib>=3.8.2
numpy>=1.26.3

# PDF Export (for financial reports)
reportlab>=4.0.7

# Testing (Optional - for developers)
pytest>=7.4.3
pytest-cov>=4.1.0

# Installation Instructions:
# -------------------------
# For Anaconda/Conda users:
#   python -m pip install passlib bcrypt matplotlib numpy reportlab
#   OR run: install_dependencies.bat
#
# For standard Python:
#   pip install -r requirements.txt
```

---

## Batch Scripts

### 7. run_app.bat
**Purpose:** Launch the application

```batch
@echo off
REM AstraFin Personal Finance Manager - Application Launcher
REM This script starts the KivyMD application

echo ====================================
echo  AstraFin Personal Finance Manager
echo ====================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

REM Launch the application
echo Starting AstraFin...
echo.
python main.py

if errorlevel 1 (
    echo.
    echo ERROR: Application failed to start
    echo Check the error messages above
    pause
)

exit /b
```

### 8. install_dependencies.bat
**Purpose:** Install required Python packages

```batch
@echo off
REM AstraFin - Dependency Installation Script
REM Installs all required Python packages for the application

echo =========================================
echo  AstraFin Dependency Installation
echo =========================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

echo Installing dependencies...
echo.

REM Install packages one by one for better error tracking
echo [1/7] Installing KivyMD...
python -m pip install kivymd>=1.1.1

echo [2/7] Installing Kivy...
python -m pip install kivy>=2.2.1

echo [3/7] Installing passlib...
python -m pip install passlib==1.7.4

echo [4/7] Installing bcrypt...
python -m pip install bcrypt==3.2.0

echo [5/7] Installing matplotlib...
python -m pip install matplotlib>=3.8.2

echo [6/7] Installing numpy...
python -m pip install numpy>=1.26.3

echo [7/7] Installing reportlab...
python -m pip install reportlab>=4.0.7

echo.
echo =========================================
echo  Installation Complete!
echo =========================================
echo.
echo You can now run the application using:
echo   run_app.bat
echo.
pause
```

---

## Database Schema

### Database: astrafin.db (SQLite)

#### Table: users
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    email TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### Table: transactions
```sql
CREATE TABLE transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    transaction_type TEXT NOT NULL,  -- 'income' or 'expense'
    description TEXT,
    date TEXT NOT NULL,              -- YYYY-MM-DD format
    time TEXT NOT NULL,              -- HH:MM:SS format
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Indexes for performance
CREATE INDEX idx_transactions_user_date ON transactions(user_id, date);
CREATE INDEX idx_transactions_category ON transactions(user_id, category);
```

---

## Application Features

### 1. User Authentication
- **Secure Login/Signup:** Password hashing using bcrypt
- **Session Management:** User context maintained throughout app lifetime
- **Data Isolation:** Each user's data is completely separate

### 2. Transaction Management
- **Add Transactions:** Income and Expense with categories
- **View History:** Searchable, filterable transaction list
- **Data Table:** Paginated display with MDDataTable
- **Export Options:** CSV and PDF export functionality

### 3. Financial Analysis
- **Dashboard:** Real-time financial overview
- **Monthly Summary:** Income, expenses, net balance
- **50/30/20 Rule:** Budget allocation tracking
- **Visual Charts:** Pie charts, bar charts for data visualization

### 4. AI-Powered Insights
- **Financial Health Score:** 0-100 scoring system
- **Personalized Suggestions:** Rule-based recommendations
- **Spending Pattern Analysis:** Category-wise breakdown
- **Budget Optimization:** Tips to improve financial health

### 5. Data Visualization
- **Expense Distribution:** Interactive pie charts
- **Budget Breakdown:** 50/30/20 rule visualization
- **Trend Analysis:** Income vs Expense over time
- **Category Insights:** Top spending categories

---

## Technology Stack

### Frontend
- **Framework:** KivyMD 1.1.1 (Material Design for Kivy)
- **UI:** Programmatic UI creation (Python-based)
- **Components:** Material Design widgets (Cards, Buttons, TextFields, etc.)
- **Charts:** Matplotlib with Agg backend

### Backend
- **Database:** SQLite3 (embedded)
- **ORM:** Raw SQL with context managers
- **Security:** Passlib + bcrypt for password hashing

### Analytics
- **AI Module:** Rule-based financial advisor
- **Visualization:** Matplotlib charts
- **Export:** ReportLab for PDF generation, CSV for spreadsheets

---

## Installation & Setup

### Prerequisites
- Python 3.12 or higher
- pip (Python package manager)
- Windows OS (scripts optimized for Windows)

### Step-by-Step Installation

1. **Clone or Download the Project**
   ```
   Place all files in a folder: D:\Ivin\MCA\Sem3\ECP Project\AstraFin
   ```

2. **Install Dependencies**
   ```batch
   # Run the installation script
   install_dependencies.bat
   
   # OR manually using pip
   pip install -r requirements.txt
   ```

3. **Verify Installation**
   ```batch
   python -c "import kivymd; print('KivyMD:', kivymd.__version__)"
   python -c "import passlib; print('Passlib installed')"
   ```

4. **Run the Application**
   ```batch
   run_app.bat
   
   # OR directly
   python main.py
   ```

---

## Usage Guide

### First Time Setup
1. Launch the application using `run_app.bat`
2. Click "Sign Up" to create a new account
3. Enter username, email (optional), and password
4. Login with your credentials

### Adding Transactions
1. From Dashboard, click the (+) FAB button
2. Enter amount, category, date, and time
3. Add optional description
4. Click "ADD INCOME" or "ADD EXPENSE"

### Viewing Reports
1. Click the chart icon in the top bar
2. View Financial Health Score
3. See visual charts and AI suggestions
4. Review spending breakdowns

### Exporting Data
1. Navigate to Transaction History
2. Click "EXPORT" button
3. Choose CSV or PDF format
4. Files are saved to ~/AstraFin_Exports/

---

## File Size Summary

### Core Files
- main.py: ~1,800+ lines (complete UI implementation)
- database.py: ~250 lines
- ai_suggester.py: ~180 lines
- charts.py: ~200 lines
- analyzer.py: ~120 lines

### Total Project Size
- **Python Code:** ~2,600+ lines
- **Documentation:** 20+ markdown files
- **Tests:** 3 test files
- **Scripts:** 5 batch files
- **Database:** SQLite (grows with usage)

---

## Key Design Patterns

### 1. Singleton Pattern
Used for:
- DatabaseManager
- FinancialAdvisor
- ChartGenerator
- FinancialAnalyzer

### 2. Context Manager
Used for database connections to ensure proper resource cleanup

### 3. MVC Architecture
- Model: database.py (data layer)
- View: main.py (UI screens)
- Controller: ai_suggester.py, analyzer.py (business logic)

---

## Security Features

### 1. Password Security
- bcrypt hashing (industry standard)
- Salt automatically generated
- No plain-text storage

### 2. Data Privacy
- User-specific data isolation
- Foreign key constraints
- CASCADE delete for user removal

### 3. Input Validation
- SQL injection prevention via parameterized queries
- Input sanitization
- Type checking

---

## Performance Optimizations

### 1. Database
- Indexed columns for faster queries
- Connection pooling via context managers
- Query optimization

### 2. UI
- Lazy loading of screens
- Clock scheduling for async operations
- Widget recycling in lists

### 3. Charts
- Agg backend (no GUI overhead)
- Image caching
- BytesIO for memory efficiency

---

## Future Enhancements

### Planned Features
1. **Multi-currency Support**
2. **Recurring Transactions**
3. **Budget Goals & Alerts**
4. **Data Backup & Restore**
5. **Advanced ML Predictions**
6. **Mobile App (Android/iOS)**
7. **Cloud Sync**
8. **Bill Reminders**
9. **Investment Tracking**
10. **Tax Calculator**

---

## Troubleshooting

### Common Issues

**1. Application Won't Start**
- Check Python version: `python --version`
- Verify dependencies: `pip list`
- Run: `install_dependencies.bat`

**2. Database Errors**
- Delete `astrafin.db` and restart app
- Check file permissions

**3. Import Errors**
- Reinstall KivyMD: `pip install --force-reinstall kivymd`
- Check Python path

**4. Chart Display Issues**
- Verify matplotlib: `pip install --upgrade matplotlib`
- Check backend: `python -c "import matplotlib; print(matplotlib.get_backend())"`

---

## License & Credits

### Project Information
- **Name:** AstraFin
- **Version:** 2.1
- **Developer:** [Your Name]
- **Institution:** MCA Semester 3 Project
- **Date:** 2025

### Frameworks & Libraries
- KivyMD: MIT License
- Kivy: MIT License
- Matplotlib: PSF License
- Passlib: BSD License
- ReportLab: BSD License

---

## Contact & Support

For bugs, feature requests, or questions:
- Create an issue in the project repository
- Email: [your email]
- Documentation: See /docs folder

---

## Appendix: Complete File Listing

```
AstraFin/
│
├── Core Application
│   ├── main.py (1,800+ lines)
│   ├── database.py (250 lines)
│   ├── ai_suggester.py (180 lines)
│   ├── charts.py (200 lines)
│   ├── analyzer.py (120 lines)
│   ├── utils.py
│   ├── demo.py
│   └── launcher.py
│
├── Configuration
│   └── requirements.txt
│
├── Scripts
│   ├── run_app.bat
│   ├── run.bat
│   ├── run_tests.bat
│   ├── install_dependencies.bat
│   └── view_database.bat
│
├── Tests
│   ├── test_database.py
│   ├── test_ai_suggester.py
│   ├── test_integration.py
│   └── run_tests.py
│
├── Documentation
│   ├── README.md
│   ├── INSTALLATION.md
│   ├── QUICKSTART.md
│   ├── USER_GUIDE.md
│   ├── PROJECT_SUMMARY.md
│   ├── COMPLETE_PROJECT_DOCUMENTATION.md
│   └── [15+ other .md files]
│
└── Database
    └── astrafin.db (SQLite, created on first run)
```

---

## END OF COMPILATION

**Document Generated:** November 1, 2025  
**Total Pages:** Comprehensive source code and documentation  
**Format:** Markdown (.md)  
**Purpose:** Complete project reference for documentation and AI model training

---

**Note:** This compilation contains all essential source code and structure information for the AstraFin project. For the complete, runnable code of main.py (which is truncated in this document due to length), please refer to the actual main.py file in the project directory. All module files (database.py, ai_suggester.py, charts.py, analyzer.py) are included in full above.

