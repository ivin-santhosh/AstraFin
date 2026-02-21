"""
AstraFin Smart Launcher
Intelligent application launcher with auto-healing capabilities
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def main():
    """Main launcher with dependency checking and auto-installation."""

    print("\n" + "="*70)
    print("   ASTRAFIN PERSONAL FINANCE MANAGER v1.0.0")
    print("="*70)
    print("Initializing application...")
    print("="*70 + "\n")

    # Step 1: Check and install dependencies
    try:
        from dependency_manager import auto_install_dependencies

        if not auto_install_dependencies():
            print("\n❌ Failed to install dependencies. Please resolve manually.")
            print("See dependency_install.log for details.")
            input("\nPress Enter to exit...")
            sys.exit(1)

    except Exception as e:
        print(f"\n⚠️ Warning: Dependency check failed: {e}")
        print("Attempting to continue anyway...\n")

    # Step 2: Verify critical modules before importing main app
    critical_imports = {
        'database': 'Database module',
        'ai_suggester': 'AI Suggester module',
    }

    for module, description in critical_imports.items():
        try:
            __import__(module)
            print(f"✓ {description} loaded")
        except ImportError as e:
            print(f"✗ Failed to load {description}: {e}")
            input("\nPress Enter to exit...")
            sys.exit(1)

    # Step 3: Launch main application
    try:
        print("\n" + "="*70)
        print("Launching AstraFin...")
        print("="*70 + "\n")

        from main import AstraFinApp

        app = AstraFinApp()
        app.run()

    except ImportError as e:
        print(f"\n❌ Failed to import application: {e}")
        print("\nTroubleshooting:")
        print("1. Ensure all files are in the correct location")
        print("2. Check that screens/screens.kv exists")
        print("3. Run: python dependency_manager.py")
        input("\nPress Enter to exit...")
        sys.exit(1)

    except Exception as e:
        print(f"\n❌ Application error: {e}")
        import traceback
        traceback.print_exc()
        input("\nPress Enter to exit...")
        sys.exit(1)


if __name__ == '__main__':
    main()

