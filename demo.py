"""
AstraFin Demo Script
Standalone script to add sample transactions directly to the database
"""

import os
import sys
from datetime import datetime

# Import modules
from database import get_database

def add_sample_transaction(amount=1000, category="Demo Income", trans_type="income"):
    """
    Add a sample transaction directly to the database.

    Args:
        amount: Transaction amount (default 1000)
        category: Transaction category
        trans_type: 'income' or 'expense'
    """
    print("\n" + "="*70)
    print("  ASTRAFIN DEMO - ADDING SAMPLE TRANSACTION")
    print("="*70 + "\n")

    try:
        # Initialize database
        db = get_database()
        print("✓ Database connected successfully")

        # For demo purposes, we'll use user_id = 1
        # In a real scenario, you'd authenticate first
        user_id = 1

        # Check if user exists
        user_info = db.get_user_info(user_id)
        if not user_info:
            print("\n⚠️  No user found with ID 1. Creating demo user...")
            success, msg = db.create_user("demo_user", "demo123", "demo@astrafin.com")
            if success:
                print("✓ Demo user created successfully")
                # Get the new user_id
                _, user_id = db.verify_user("demo_user", "demo123")
            else:
                print(f"✗ Failed to create demo user: {msg}")
                return
        else:
            print(f"✓ Using existing user: {user_info['username']}")

        # Add transaction
        print(f"\nAdding {trans_type} transaction:")
        print(f"  Amount: ₹{amount}")
        print(f"  Category: {category}")
        print(f"  Date: {datetime.now().strftime('%Y-%m-%d')}")

        success, message = db.add_transaction(
            user_id=user_id,
            amount=amount,
            category=category,
            transaction_type=trans_type,
            description=f"Demo transaction added on {datetime.now().strftime('%B %d, %Y at %I:%M %p')}",
            date=datetime.now().strftime('%Y-%m-%d')
        )

        if success:
            print(f"\n✅ {message}")
            print(f"✅ Transaction of ₹{amount} added successfully!")

            # Show summary
            print("\n" + "="*70)
            print("  CURRENT MONTH SUMMARY")
            print("="*70)
            now = datetime.now()
            summary = db.get_monthly_summary(user_id, now.year, now.month)
            print(f"\n💰 Total Income:  ₹{summary['total_income']:>12,.2f}")
            print(f"💸 Total Expense: ₹{summary['total_expense']:>12,.2f}")
            print(f"{'─' * 45}")
            print(f"💵 Net Balance:   ₹{summary['net_balance']:>12,.2f}\n")
        else:
            print(f"\n❌ Failed to add transaction: {message}")

    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


def main():
    """Main function to run the demo script."""
    import argparse

    parser = argparse.ArgumentParser(description='AstraFin Demo - Add sample transactions')
    parser.add_argument('--amount', type=float, default=1000, help='Transaction amount (default: 1000)')
    parser.add_argument('--category', type=str, default='Demo Income', help='Transaction category')
    parser.add_argument('--type', type=str, default='income', choices=['income', 'expense'],
                       help='Transaction type (income or expense)')

    args = parser.parse_args()

    add_sample_transaction(args.amount, args.category, args.type)

    print("\n" + "="*70)
    print("  Demo completed. Launch the AstraFin app to see the changes.")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
