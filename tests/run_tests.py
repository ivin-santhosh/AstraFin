"""
Test Runner for AstraFin Personal Finance Manager
Runs all test suites and generates a comprehensive report.
"""

import unittest
import sys
import os
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def run_all_tests():
    """Run all test suites and generate report."""

    print("=" * 80)
    print("🚀 ASTRAFIN PERSONAL FINANCE MANAGER - TEST SUITE")
    print("=" * 80)
    print(f"📅 Test Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)
    print()

    # Create test loader
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Load all test modules
    print("📦 Loading Test Modules...")

    try:
        from test_database import TestDatabaseManager
        suite.addTests(loader.loadTestsFromTestCase(TestDatabaseManager))
        print("   ✅ Database tests loaded")
    except Exception as e:
        print(f"   ❌ Failed to load database tests: {e}")

    try:
        from test_ai_suggester import TestFinancialAdvisor
        suite.addTests(loader.loadTestsFromTestCase(TestFinancialAdvisor))
        print("   ✅ AI Suggester tests loaded")
    except Exception as e:
        print(f"   ❌ Failed to load AI suggester tests: {e}")

    try:
        from test_integration import TestIntegration
        suite.addTests(loader.loadTestsFromTestCase(TestIntegration))
        print("   ✅ Integration tests loaded")
    except Exception as e:
        print(f"   ❌ Failed to load integration tests: {e}")

    print()
    print("=" * 80)
    print("🧪 RUNNING TESTS...")
    print("=" * 80)
    print()

    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Print summary
    print()
    print("=" * 80)
    print("📊 TEST RESULTS SUMMARY")
    print("=" * 80)
    print(f"✅ Tests Run: {result.testsRun}")
    print(f"✅ Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"❌ Failures: {len(result.failures)}")
    print(f"⚠️  Errors: {len(result.errors)}")
    print(f"⏭️  Skipped: {len(result.skipped)}")
    print("=" * 80)

    if result.wasSuccessful():
        print("🎉 ALL TESTS PASSED! The application is production-ready!")
        print("=" * 80)
        return True
    else:
        print("⚠️  SOME TESTS FAILED! Please review the errors above.")
        print("=" * 80)
        return False


if __name__ == '__main__':
    success = run_all_tests()
    sys.exit(0 if success else 1)

