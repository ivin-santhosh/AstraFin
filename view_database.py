"""
Quick Database Viewer for AstraFin
Run this script to view your database contents
"""

import sqlite3
import os
from datetime import datetime

# Get database path
user_home = os.path.expanduser("~")
db_path = os.path.join(user_home, ".astrafin", "astrafin.db")

print("=" * 70)
print("AstraFin Database Viewer")
print("=" * 70)
print(f"Database Location: {db_path}")
print()

if not os.path.exists(db_path):
    print("ERROR: Database not found!")
    print("Please run the AstraFin app first to create the database.")
    exit()

# Connect to database
conn = sqlite3.connect(db_path)
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

print("Database Size:", os.path.getsize(db_path), "bytes")
print()

# Show all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
print("Tables in database:")
for table in tables:
    print(f"  - {table[0]}")
print()

# Show users
print("=" * 70)
print("USERS:")
print("=" * 70)
cursor.execute("SELECT id, username, email, created_at FROM users")
users = cursor.fetchall()
if users:
    for user in users:
        print(f"ID: {user[0]}")
        print(f"  Username: {user[1]}")
        print(f"  Email: {user[2] if user[2] else 'Not provided'}")
        print(f"  Created: {user[3]}")
        print()
else:
    print("No users found.")
    print()

# Show transaction summary
print("=" * 70)
print("TRANSACTIONS SUMMARY:")
print("=" * 70)
cursor.execute("""
    SELECT 
        u.username,
        COUNT(*) as total_transactions,
        SUM(CASE WHEN t.transaction_type = 'income' THEN t.amount ELSE 0 END) as total_income,
        SUM(CASE WHEN t.transaction_type = 'expense' THEN t.amount ELSE 0 END) as total_expenses
    FROM transactions t
    JOIN users u ON t.user_id = u.id
    GROUP BY u.username
""")
summaries = cursor.fetchall()
if summaries:
    for summary in summaries:
        print(f"User: {summary[0]}")
        print(f"  Total Transactions: {summary[1]}")
        print(f"  Total Income: ₹{summary[2]:,.2f}")
        print(f"  Total Expenses: ₹{summary[3]:,.2f}")
        print(f"  Net Balance: ₹{summary[2] - summary[3]:,.2f}")
        print()
else:
    print("No transactions found.")
    print()

# Show recent transactions
print("=" * 70)
print("RECENT TRANSACTIONS (Last 10):")
print("=" * 70)
cursor.execute("""
    SELECT 
        u.username,
        t.date,
        t.time,
        t.transaction_type,
        t.category,
        t.amount,
        t.description
    FROM transactions t
    JOIN users u ON t.user_id = u.id
    ORDER BY t.date DESC, t.time DESC
    LIMIT 10
""")
transactions = cursor.fetchall()
if transactions:
    for i, trans in enumerate(transactions, 1):
        print(f"{i}. {trans[0]} - {trans[1]} {trans[2]}")
        print(f"   Type: {trans[3].upper()}")
        print(f"   Category: {trans[4]}")
        print(f"   Amount: ₹{trans[5]:,.2f}")
        print(f"   Description: {trans[6] if trans[6] else 'N/A'}")
        print()
else:
    print("No transactions found.")

# Show categories
print("=" * 70)
print("EXPENSE CATEGORIES:")
print("=" * 70)
cursor.execute("""
    SELECT 
        category,
        COUNT(*) as count,
        SUM(amount) as total
    FROM transactions
    WHERE transaction_type = 'expense'
    GROUP BY category
    ORDER BY total DESC
""")
categories = cursor.fetchall()
if categories:
    for cat in categories:
        print(f"  {cat[0]}: {cat[1]} transactions, ₹{cat[2]:,.2f} total")
else:
    print("No expense categories found.")

conn.close()

print()
print("=" * 70)
print("To open the database in a GUI tool:")
print("1. Download 'DB Browser for SQLite' from https://sqlitebrowser.org")
print("2. Open the database file at:")
print(f"   {db_path}")
print("=" * 70)

