# AstraFin - Complete Source Code Index & Reference

## Document Purpose
This document provides a complete index of all source code files in the AstraFin project with their locations, purposes, and key information. Use this as a reference guide to navigate the entire codebase.

---

## Quick Navigation
- [Python Source Files](#python-source-files)
- [Configuration Files](#configuration-files)
- [Batch Scripts](#batch-scripts)
- [Test Files](#test-files)
- [Documentation Files](#documentation-files)
- [UI Files](#ui-files)
- [Database Information](#database-information)

---

## Python Source Files

### 1. main.py
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\main.py`
- **Size:** ~1,750+ lines
- **Purpose:** Main application entry point with all UI screens
- **Key Classes:**
  - `LoginScreen` - User authentication screen
  - `SignupScreen` - User registration screen
  - `DashboardScreen` - Main dashboard with financial overview
  - `ReportsScreen` - Reports, charts, and AI suggestions
  - `TransactionHistoryScreen` - Transaction table with export
  - `AstraFinApp` - Main MDApp class
- **Dependencies:** kivymd, kivy, database, ai_suggester, charts
- **Entry Point:** Yes (if __name__ == "__main__")

### 2. database.py
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\database.py`
- **Size:** ~280 lines
- **Purpose:** SQLite database management with secure authentication
- **Key Class:** `DatabaseManager`
- **Key Methods:**
  - `create_user()` - User registration with password hashing
  - `verify_user()` - User authentication
  - `add_transaction()` - Add income/expense transaction
  - `get_transactions()` - Retrieve transactions with filters
  - `get_monthly_summary()` - Calculate monthly financial summary
  - `get_unique_categories()` - Get user's transaction categories
- **Security:** bcrypt password hashing with passlib
- **Singleton:** `get_database()` function

### 3. ai_suggester.py
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\ai_suggester.py`
- **Size:** ~200 lines
- **Purpose:** Rule-based AI financial advisor
- **Key Class:** `FinancialAdvisor`
- **Key Methods:**
  - `calculate_50_30_20_breakdown()` - Categorize expenses
  - `calculate_financial_health_score()` - Score 0-100
  - `generate_suggestions()` - Personalized financial tips
- **Algorithm:** 50/30/20 budgeting rule
- **Categories:**
  - Needs: rent, utilities, groceries, insurance, healthcare
  - Wants: entertainment, dining, shopping, travel
- **Singleton:** `get_financial_advisor()` function

### 4. charts.py
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\charts.py`
- **Size:** ~220 lines
- **Purpose:** Generate financial visualization charts
- **Key Class:** `ChartGenerator`
- **Key Methods:**
  - `generate_expense_pie_chart()` - Expense distribution
  - `generate_50_30_20_chart()` - Budget breakdown bar chart
  - `generate_trend_chart()` - Income vs expense trend
- **Technology:** matplotlib with Agg backend
- **Output:** BytesIO objects (PNG images)
- **Singleton:** `get_chart_generator()` function

### 5. analyzer.py
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\analyzer.py`
- **Size:** ~140 lines
- **Purpose:** Advanced financial data analysis
- **Key Class:** `FinancialAnalyzer`
- **Key Methods:**
  - `analyze_spending_patterns()` - Detect spending trends
  - `detect_anomalies()` - Identify unusual transactions
  - `generate_forecast()` - Predict future expenses
- **Features:**
  - Day-of-week spending analysis
  - Statistical anomaly detection
  - Simple forecasting
- **Singleton:** `get_financial_analyzer()` function

### 6. utils.py
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\utils.py`
- **Size:** Variable (utility functions)
- **Purpose:** Helper functions and utilities
- **Contents:** (Check file for specific utilities)

### 7. demo.py
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\demo.py`
- **Purpose:** Generate demo data for testing
- **Usage:** Populate database with sample transactions

### 8. launcher.py
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\launcher.py`
- **Purpose:** Alternative application launcher

### 9. dependency_manager.py
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\dependency_manager.py`
- **Purpose:** Manage and verify Python dependencies

### 10. view_database.py
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\view_database.py`
- **Purpose:** CLI tool to view database contents
- **Usage:** `python view_database.py`

---

## Configuration Files

### 1. requirements.txt
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\requirements.txt`
- **Purpose:** Python package dependencies
- **Key Packages:**
  ```
  kivymd>=1.1.1
  kivy>=2.2.1
  passlib==1.7.4
  bcrypt==3.2.0
  matplotlib>=3.8.2
  numpy>=1.26.3
  reportlab>=4.0.7
  pytest>=7.4.3
  pytest-cov>=4.1.0
  ```
- **Installation:** `pip install -r requirements.txt`

---

## Batch Scripts

### 1. run_app.bat
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\run_app.bat`
- **Purpose:** Launch the AstraFin application
- **Usage:** Double-click or run in cmd: `run_app.bat`
- **Command:** `python main.py`

### 2. run.bat
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\run.bat`
- **Purpose:** Quick start script (alternate launcher)

### 3. install_dependencies.bat
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\install_dependencies.bat`
- **Purpose:** Install all required Python packages
- **Usage:** Run once before first use
- **Process:** Installs packages one-by-one with progress

### 4. run_tests.bat
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\run_tests.bat`
- **Purpose:** Execute test suite
- **Command:** `python -m pytest tests/`

### 5. view_database.bat
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\view_database.bat`
- **Purpose:** Launch database viewer tool
- **Command:** `python view_database.py`

---

## Test Files

### 1. test_database.py
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\tests\test_database.py`
- **Purpose:** Unit tests for database module
- **Tests:**
  - User creation
  - User authentication
  - Transaction CRUD operations
  - Query functions

### 2. test_ai_suggester.py
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\tests\test_ai_suggester.py`
- **Purpose:** Unit tests for AI advisor
- **Tests:**
  - 50/30/20 calculation
  - Health score calculation
  - Suggestion generation

### 3. test_integration.py
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\tests\test_integration.py`
- **Purpose:** Integration tests
- **Tests:** End-to-end workflows

### 4. run_tests.py
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\tests\run_tests.py`
- **Purpose:** Test runner script

---

## UI Files

### 1. screens.kv (Optional)
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\screens\screens.kv`
- **Purpose:** Kivy language UI definitions (if used)
- **Note:** Current version uses programmatic UI in main.py

---

## Documentation Files

All located in: `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\`

### Core Documentation
1. **README.md** - Project overview and quick start
2. **INSTALLATION.md** - Detailed installation guide
3. **QUICKSTART.md** - Quick start tutorial
4. **QUICK_START_GUIDE.md** - User quick reference
5. **DOCUMENTATION.md** - Complete project documentation
6. **COMPLETE_PROJECT_DOCUMENTATION.md** - Comprehensive docs
7. **COMPLETE_SOURCE_CODE_COMPILATION.md** - Full source code reference

### Technical Documentation
8. **PROJECT_STRUCTURE.md** - Codebase organization
9. **PROJECT_SUMMARY.md** - Executive summary
10. **PROJECT_PROMPT_AND_OVERVIEW.md** - Original requirements
11. **SYSTEM_DOCUMENTATION_INTRODUCTION.md** - System architecture
12. **ER_DIAGRAM_COMPLETE_SPECIFICATION.md** - Database design

### Feature Documentation
13. **ADVANCED_FEATURES_SUMMARY.md** - Advanced features guide
14. **EXPORT_FEATURES_GUIDE.md** - Data export documentation
15. **AI_SUGGESTIONS_GUIDE.md** - AI advisor documentation

### Development Documentation
16. **IMPLEMENTATION_REPORT.md** - Implementation details
17. **DEBUGGING_FIXES_REPORT.md** - Bug fixes and solutions
18. **SETUP_CHECKLIST.md** - Setup verification checklist
19. **ANACONDA_INSTALLATION.md** - Conda-specific install guide

### User Documentation (docs/ folder)
20. **docs/USER_GUIDE.md** - Complete user manual
21. **docs/PROJECT_SUMMARY.md** - Project summary
22. **docs/PROJECT_STRUCTURE.md** - Structure overview
23. **docs/ANDROID_CONVERSION_GUIDE.md** - Mobile port guide

---

## Database Information

### Database File
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\astrafin.db`
- **Type:** SQLite3
- **Created:** On first application run
- **Size:** Grows with usage (typically 100KB - 10MB)

### Database Schema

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
    date TEXT NOT NULL,              -- Format: YYYY-MM-DD
    time TEXT NOT NULL,              -- Format: HH:MM:SS
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

#### Indexes
```sql
CREATE INDEX idx_transactions_user_date ON transactions(user_id, date);
CREATE INDEX idx_transactions_category ON transactions(user_id, category);
```

### Database Operations
- **View Data:** Run `view_database.bat`
- **Backup:** Copy `astrafin.db` to safe location
- **Reset:** Delete `astrafin.db` (will recreate on next run)
- **Location:** Same directory as main.py

---

## Package Structure

### app/ Package
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\app\`
- **Purpose:** Application package structure
- **Subpackages:**
  - `app/core/` - Core business logic
  - `app/data/` - Data handling modules
  - `app/ui/` - UI components
- **Files:** All contain `__init__.py`

### tests/ Package
- **Location:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin\tests\`
- **Purpose:** Test suite
- **Framework:** pytest
- **Run Command:** `pytest tests/` or `run_tests.bat`

---

## Key Application Workflows

### 1. User Registration Flow
```
main.py (SignupScreen)
    → database.py (create_user)
        → passlib.hash.bcrypt (hash password)
            → SQLite INSERT
```

### 2. Login Flow
```
main.py (LoginScreen)
    → database.py (verify_user)
        → passlib.hash.bcrypt (verify password)
            → Return user_id if valid
```

### 3. Add Transaction Flow
```
main.py (DashboardScreen.add_transaction)
    → database.py (add_transaction)
        → SQLite INSERT
            → main.py (load_dashboard_data)
```

### 4. View Reports Flow
```
main.py (ReportsScreen.on_enter)
    → database.py (get_monthly_summary)
    → ai_suggester.py (calculate_health_score, generate_suggestions)
    → charts.py (generate_pie_chart, generate_50_30_20_chart)
    → main.py (display charts and suggestions)
```

### 5. Export Data Flow
```
main.py (TransactionHistoryScreen.export_csv/pdf)
    → database.py (get_transactions)
    → csv module / reportlab (generate file)
    → Save to ~/AstraFin_Exports/
```

---

## Important File Relationships

### Dependency Graph
```
main.py
    ├── database.py
    ├── ai_suggester.py
    ├── charts.py
    └── analyzer.py

database.py
    ├── sqlite3 (stdlib)
    ├── passlib
    └── bcrypt

ai_suggester.py
    └── (no external dependencies)

charts.py
    ├── matplotlib
    └── numpy

analyzer.py
    └── (no external dependencies)
```

### Import Chain
```
main.py imports:
    - database (get_database)
    - ai_suggester (get_financial_advisor)
    - charts (get_chart_generator)

All modules use singleton pattern
```

---

## Code Statistics

### Total Lines of Code (Approximate)
- **main.py:** 1,750 lines
- **database.py:** 280 lines
- **ai_suggester.py:** 200 lines
- **charts.py:** 220 lines
- **analyzer.py:** 140 lines
- **utils.py:** 50 lines
- **Tests:** 300 lines
- **Total Python:** ~2,940 lines

### Total Files
- **Python files:** 19
- **Batch scripts:** 5
- **Documentation:** 23+ markdown files
- **Configuration:** 1 (requirements.txt)
- **Database:** 1 (astrafin.db)

### Project Size
- **Total Directory Size:** ~5-10 MB (excluding database)
- **Database Size:** 100KB - 10MB (depends on usage)
- **Documentation Size:** ~500KB

---

## How to Use This Index

### For Documentation Creation
1. Read this index to understand file locations
2. Access each file at its specified location
3. Extract code and comments for documentation
4. Use the workflow diagrams to explain features

### For AI Model Training
1. Provide this index as context
2. Reference specific files by location
3. Use the dependency graph for understanding
4. Include code statistics for analysis

### For Debugging
1. Use workflow diagrams to trace issues
2. Check file relationships for import errors
3. Reference key methods for functionality
4. Consult test files for expected behavior

### For Feature Addition
1. Identify relevant files from purpose descriptions
2. Check dependency graph for impact
3. Review key methods before modification
4. Update tests after changes

---

## Quick Access Commands

### View Database
```cmd
cd "D:\Ivin\MCA\Sem3\ECP Project\AstraFin"
python view_database.py
```

### Run Application
```cmd
cd "D:\Ivin\MCA\Sem3\ECP Project\AstraFin"
python main.py
```

### Run Tests
```cmd
cd "D:\Ivin\MCA\Sem3\ECP Project\AstraFin"
python -m pytest tests/ -v
```

### Install Dependencies
```cmd
cd "D:\Ivin\MCA\Sem3\ECP Project\AstraFin"
pip install -r requirements.txt
```

### Generate Coverage Report
```cmd
cd "D:\Ivin\MCA\Sem3\ECP Project\AstraFin"
python -m pytest --cov=. --cov-report=html tests/
```

---

## File Access Patterns

### Most Frequently Modified Files
1. **main.py** - UI changes, feature additions
2. **database.py** - Schema changes, query optimization
3. **ai_suggester.py** - Algorithm improvements

### Rarely Modified Files
1. **requirements.txt** - Only for new dependencies
2. **Batch scripts** - Only for command changes
3. **Test files** - Only when adding features

### Never Modified (Once Created)
1. **Documentation files** - Update rather than modify
2. **astrafin.db** - Auto-managed by application

---

## Version Control Information

### Tracked Files
- All `.py` files
- All `.md` files
- All `.bat` files
- `requirements.txt`
- `screens.kv` (if used)

### Ignored Files (Should be in .gitignore)
- `astrafin.db` (database)
- `__pycache__/` (Python cache)
- `*.pyc` (compiled Python)
- `.pytest_cache/` (test cache)
- `*.log` (log files)
- `venv/` or `env/` (virtual environment)

---

## Maintenance Checklist

### Daily
- ✓ Run application to verify functionality
- ✓ Check database file size

### Weekly
- ✓ Run test suite: `pytest tests/`
- ✓ Check for security updates: `pip list --outdated`
- ✓ Backup database: Copy `astrafin.db`

### Monthly
- ✓ Update dependencies: `pip install --upgrade -r requirements.txt`
- ✓ Review and update documentation
- ✓ Clean old exports from ~/AstraFin_Exports/

### As Needed
- ✓ Add new features
- ✓ Fix bugs
- ✓ Optimize performance
- ✓ Update AI algorithms

---

## Contact Information

### Project Details
- **Project Name:** AstraFin
- **Version:** 2.1
- **Institution:** MCA Semester 3
- **Academic Year:** 2024-2025

### Repository Location
- **Local Path:** `D:\Ivin\MCA\Sem3\ECP Project\AstraFin`

---

## Appendix: File Tree (Complete)

```
AstraFin/
│
├── Core Application Files
│   ├── main.py                          # Main application (1,750 lines)
│   ├── database.py                      # Database management (280 lines)
│   ├── ai_suggester.py                  # AI financial advisor (200 lines)
│   ├── charts.py                        # Chart generation (220 lines)
│   ├── analyzer.py                      # Financial analysis (140 lines)
│   ├── utils.py                         # Utility functions
│   ├── demo.py                          # Demo data generator
│   ├── launcher.py                      # Alternative launcher
│   ├── dependency_manager.py            # Dependency management
│   └── view_database.py                 # Database viewer tool
│
├── Configuration
│   └── requirements.txt                 # Python dependencies
│
├── Scripts
│   ├── run_app.bat                      # Application launcher
│   ├── run.bat                          # Quick start
│   ├── run_tests.bat                    # Test runner
│   ├── install_dependencies.bat         # Dependency installer
│   └── view_database.bat                # Database viewer launcher
│
├── Tests
│   ├── __init__.py
│   ├── run_tests.py                     # Test suite runner
│   ├── test_database.py                 # Database tests
│   ├── test_ai_suggester.py             # AI advisor tests
│   └── test_integration.py              # Integration tests
│
├── Documentation (Root)
│   ├── README.md
│   ├── INSTALLATION.md
│   ├── QUICKSTART.md
│   ├── QUICK_START_GUIDE.md
│   ├── DOCUMENTATION.md
│   ├── COMPLETE_PROJECT_DOCUMENTATION.md
│   ├── COMPLETE_SOURCE_CODE_COMPILATION.md
│   ├── SOURCE_CODE_INDEX.md (this file)
│   ├── PROJECT_STRUCTURE.md
│   ├── PROJECT_SUMMARY.md
│   ├── PROJECT_PROMPT_AND_OVERVIEW.md
│   ├── SYSTEM_DOCUMENTATION_INTRODUCTION.md
│   ├── ER_DIAGRAM_COMPLETE_SPECIFICATION.md
│   ├── ADVANCED_FEATURES_SUMMARY.md
│   ├── EXPORT_FEATURES_GUIDE.md
│   ├── IMPLEMENTATION_REPORT.md
│   ├── DEBUGGING_FIXES_REPORT.md
│   ├── SETUP_CHECKLIST.md
│   └── ANACONDA_INSTALLATION.md
│
├── Documentation (docs/)
│   ├── USER_GUIDE.md
│   ├── PROJECT_SUMMARY.md
│   ├── PROJECT_STRUCTURE.md
│   └── ANDROID_CONVERSION_GUIDE.md
│
├── UI Screens
│   └── screens/
│       └── screens.kv                   # Kivy language file (optional)
│
├── Application Package
│   └── app/
│       ├── __init__.py
│       ├── core/
│       │   └── __init__.py
│       ├── data/
│       │   └── __init__.py
│       └── ui/
│           └── __init__.py
│
├── Database
│   └── astrafin.db                      # SQLite database (auto-created)
│
└── Cache/Build (ignored)
    └── __pycache__/                     # Python bytecode cache
        ├── ai_suggester.cpython-312.pyc
        ├── charts.cpython-312.pyc
        ├── database.cpython-312.pyc
        ├── dependency_manager.cpython-312.pyc
        └── main.cpython-312.pyc
```

---

## END OF INDEX

**Document Created:** November 1, 2025  
**Purpose:** Complete source code index and reference  
**For:** Documentation, AI training, and development reference  
**Project:** AstraFin v2.1 - Personal Finance Manager

---

**Usage Note:** This index should be provided alongside `COMPLETE_SOURCE_CODE_COMPILATION.md` for a complete understanding of the AstraFin project structure and codebase.

