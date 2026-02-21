# AstraFin - Personal Finance Manager
# Complete Project Documentation

---

## 📋 TABLE OF CONTENTS

1. [Executive Summary](#executive-summary)
2. [Abstract](#abstract)
3. [Project Overview](#project-overview)
4. [System Architecture](#system-architecture)
5. [Project Structure](#project-structure)
6. [Module Description](#module-description)
7. [Database Design](#database-design)
8. [Data Flow Diagrams](#data-flow-diagrams)
9. [ER Diagram](#er-diagram)
10. [Time Series Analysis](#time-series-analysis)
11. [Architectural Diagrams](#architectural-diagrams)
12. [Technology Stack](#technology-stack)
13. [Installation & Setup](#installation--setup)
14. [User Manual](#user-manual)
15. [Testing Documentation](#testing-documentation)
16. [Future Enhancements](#future-enhancements)
17. [Conclusion](#conclusion)

---

## 📊 EXECUTIVE SUMMARY

**Project Title:** AstraFin - AI-Powered Personal Finance Manager  
**Version:** 2.1  
**Date:** October 2025  
**Developers:** MCA Semester 3 Project  
**Institution:** [Your Institution Name]

**Project Goals:**
- Develop an offline-first personal finance management application
- Implement AI-driven financial insights and suggestions
- Provide intuitive visualization of spending patterns
- Enable secure user authentication with encrypted data storage
- Support cross-platform deployment (Desktop & Mobile)

**Key Achievements:**
- ✅ 100% offline functionality with SQLite database
- ✅ 10+ AI-powered money-saving suggestions
- ✅ Real-time dashboard with 50/30/20 budget tracking
- ✅ Secure bcrypt password hashing
- ✅ Export capabilities (CSV & PDF)
- ✅ Comprehensive test coverage (19 unit tests)
- ✅ Professional dark-themed UI with KivyMD

---

## 📖 ABSTRACT

AstraFin is a comprehensive personal finance management application designed to help individuals track their income, expenses, and financial health through an intuitive interface. Built with Python and KivyMD, the application provides a modern, futuristic user experience with advanced features including:

**Core Features:**
1. **Secure Authentication System** - Multi-user support with encrypted password storage using bcrypt hashing
2. **Transaction Management** - Add, edit, delete, and categorize financial transactions with timestamps
3. **Dashboard Analytics** - Real-time overview of income, expenses, and net balance
4. **Budget Tracking** - Automatic categorization based on the 50/30/20 budgeting rule
5. **Visual Analytics** - Interactive pie charts and bar graphs for expense analysis
6. **AI Financial Advisor** - Machine learning-based suggestions for money-saving opportunities
7. **Data Export** - Generate reports in CSV and PDF formats
8. **Transaction History** - Searchable, sortable table with pagination support

**Target Users:**
- Individual users seeking to manage personal finances
- Students tracking educational expenses
- Freelancers managing multiple income sources
- Anyone wanting to improve financial literacy and habits

**Platform Support:**
- Windows (Primary)
- macOS
- Linux
- Android (via Buildozer - guide included)

---

## 🎯 PROJECT OVERVIEW

### Problem Statement

In today's digital age, many individuals struggle with:
- **Lack of visibility** into spending patterns
- **Difficulty tracking** multiple income and expense sources
- **Absence of actionable insights** for financial improvement
- **Privacy concerns** with cloud-based finance apps
- **Complex interfaces** that discourage regular usage

### Solution Approach

AstraFin addresses these challenges by providing:

1. **Offline-First Architecture**
   - All data stored locally in SQLite database
   - No internet connection required
   - Complete privacy and data ownership

2. **Intelligent Automation**
   - Automatic categorization of expenses
   - AI-powered spending pattern analysis
   - Smart budget recommendations

3. **User-Centric Design**
   - Clean, modern interface
   - Minimal clicks to add transactions
   - Visual feedback and animations
   - Mobile-like dimensions for familiarity

4. **Actionable Insights**
   - Real-time financial health score
   - Category-wise expense breakdown
   - Monthly summaries and trends
   - Personalized money-saving tips

### Key Innovations

1. **50/30/20 Budget Automation**
   - Automatic classification of expenses into Needs, Wants, and Savings
   - Visual progress tracking against budget targets
   - Percentage-based recommendations

2. **Financial Health Scoring**
   - Proprietary algorithm considering multiple factors
   - 100-point scale with color-coded ratings
   - Star-based visual representation

3. **Context-Aware Category Suggestions**
   - Recently added categories highlighted
   - Auto-complete for existing categories
   - Smart category learning

---

## 🏗️ SYSTEM ARCHITECTURE

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     PRESENTATION LAYER                       │
│  ┌──────────────────────────────────────────────────────┐  │
│  │           KivyMD User Interface (main.py)            │  │
│  │  - Login Screen    - Dashboard    - Reports          │  │
│  │  - Signup Screen   - Add Transaction   - History     │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────┐
│                     BUSINESS LOGIC LAYER                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ AI Suggester │  │    Charts    │  │   Analyzer   │     │
│  │ (ai_suggester│  │  (charts.py) │  │ (analyzer.py)│     │
│  │    .py)      │  │              │  │              │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────┐
│                      DATA ACCESS LAYER                       │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         Database Manager (database.py)               │  │
│  │  - User Management    - Transaction CRUD             │  │
│  │  - Authentication     - Analytics Queries            │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────┐
│                      PERSISTENCE LAYER                       │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              SQLite Database (astrafin.db)           │  │
│  │  Location: C:\Users\[username]\.astrafin\           │  │
│  │  Tables: users, transactions                         │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### Component Interaction Flow

```
User Input → UI Components → Event Handlers → Business Logic →
Data Access Layer → Database → Response Flow (Reverse Path)
```

---

## 📁 PROJECT STRUCTURE

### Directory Tree

```
AstraFin/
│
├── 📄 main.py                      # Main application entry point (1,743 lines)
├── 📄 database.py                  # Database management module
├── 📄 ai_suggester.py             # AI financial advisor module
├── 📄 charts.py                    # Chart generation module
├── 📄 analyzer.py                  # Financial analysis module
├── 📄 utils.py                     # Utility functions
├── 📄 launcher.py                  # Alternative launcher
├── 📄 demo.py                      # Demo data generator
├── 📄 dependency_manager.py       # Dependency checker
├── 📄 view_database.py            # Database viewer utility
│
├── 📄 requirements.txt             # Python dependencies
├── 📄 README.md                    # Quick start guide
├── 📄 DOCUMENTATION.md            # This comprehensive documentation
│
├── 🔧 run_app.bat                 # Windows launcher
├── 🔧 run_tests.bat               # Test runner
├── 🔧 install_dependencies.bat    # Dependency installer
├── 🔧 view_database.bat           # Database viewer launcher
│
├── 📂 tests/                       # Unit tests directory
│   ├── __init__.py
│   ├── test_database.py           # Database tests (19 tests)
│   ├── test_ai_suggester.py      # AI module tests
│   ├── test_integration.py        # Integration tests
│   └── run_tests.py               # Test runner script
│
├── 📂 docs/                        # Documentation files
│   ├── PROJECT_STRUCTURE.md
│   ├── USER_GUIDE.md
│   ├── ANDROID_CONVERSION_GUIDE.md
│   └── PROJECT_SUMMARY.md
│
├── 📂 app/                         # Application package
│   ├── __init__.py
│   ├── core/                      # Core functionality
│   │   └── __init__.py
│   ├── data/                      # Data models
│   │   └── __init__.py
│   └── ui/                        # UI components
│       └── __init__.py
│
├── 📂 screens/                     # KV files (if any)
│   └── screens.kv
│
└── 📂 __pycache__/                # Python cache files
    ├── database.cpython-312.pyc
    ├── ai_suggester.cpython-312.pyc
    ├── charts.cpython-312.pyc
    └── main.cpython-312.pyc
```

### File Descriptions

| File | Lines of Code | Purpose |
|------|---------------|---------|
| `main.py` | 1,743 | Core application with all UI screens |
| `database.py` | ~500 | SQLite database operations |
| `ai_suggester.py` | ~300 | AI-powered financial suggestions |
| `charts.py` | ~200 | Matplotlib chart generation |
| `analyzer.py` | ~150 | Financial analysis algorithms |
| `test_database.py` | 246 | Comprehensive database tests |

---

## 🧩 MODULE DESCRIPTION

### 1. Main Application Module (`main.py`)

**Purpose:** Central application logic and UI implementation

**Key Components:**

#### A. Screen Classes

```python
- LoginScreen          # User authentication interface
- SignupScreen         # New user registration
- DashboardScreen      # Main financial overview
- ReportsScreen        # Analytics and charts
- TransactionHistoryScreen  # Transaction table with export
```

#### B. Key Features

1. **Programmatic UI Creation**
   - No external KV files required
   - Dynamic widget generation
   - Responsive layout management

2. **Authentication Flow**
   ```
   App Start → Login Screen → Verify Credentials → Dashboard
                             ↓ (Failed)
                        Error Dialog
   ```

3. **Dashboard Features**
   - Monthly income/expense summary
   - Net balance calculation
   - 50/30/20 budget cards
   - Recent transactions list
   - FAB (Floating Action Button) for quick add

4. **Transaction Dialog**
   - Amount input with validation
   - Category dropdown with autocomplete
   - Date and time pickers
   - Description field
   - Dual buttons (Add Income / Add Expense)

---

### 2. Database Module (`database.py`)

**Purpose:** Handle all data persistence operations

**Class:** `DatabaseManager`

**Key Methods:**

```python
# User Management
- create_user(username, password, email)
- verify_user(username, password)
- get_user_info(user_id)

# Transaction Management
- add_transaction(user_id, amount, category, type, description, date, time)
- get_transactions(user_id, limit=None)
- update_transaction(transaction_id, user_id, **kwargs)
- delete_transaction(transaction_id, user_id)

# Analytics
- get_monthly_summary(user_id, year, month)
- get_category_totals(user_id, transaction_type)
- get_total_balance(user_id)
- get_unique_categories(user_id)
```

**Security Features:**
- Bcrypt password hashing with salt
- SQL injection prevention via parameterized queries
- Transaction-based operations for data integrity
- Context managers for safe connection handling

**Database Location:**
```
Windows: C:\Users\[username]\.astrafin\astrafin.db
Linux/Mac: ~/.astrafin/astrafin.db
```

---

### 3. AI Suggester Module (`ai_suggester.py`)

**Purpose:** Provide intelligent financial recommendations

**Class:** `FinancialAdvisor`

**Core Algorithms:**

#### A. 50/30/20 Budget Breakdown

```python
def calculate_50_30_20_breakdown(expenses_by_category):
    """
    Categorizes expenses into:
    - Needs (50%): Rent, Utilities, Groceries, Healthcare, Insurance
    - Wants (30%): Entertainment, Dining, Shopping, Travel
    - Savings (20%): Remaining income after expenses
    """
    # Algorithm implementation
```

#### B. Financial Health Score

**Scoring Formula:**
```
Base Score = 50 points

+ Income/Expense Ratio Factor (max 25 points)
+ Budget Adherence Factor (max 15 points)
+ Category Diversity Factor (max 10 points)

Total: 0-100 points
```

**Rating Scale:**
- 85-100: Excellent (5 stars)
- 70-84: Good (4 stars)
- 50-69: Fair (3 stars)
- 30-49: Needs Work (2 stars)
- 0-29: Critical (1 star)

#### C. Suggestion Generation

**10+ Smart Suggestions:**
1. High spending category alerts
2. Savings rate recommendations
3. Budget rebalancing tips
4. Category-specific reduction strategies
5. Income diversification advice
6. Emergency fund recommendations
7. Debt management tips (if applicable)
8. Subscription optimization
9. Seasonal spending warnings
10. Goal-based saving plans

---

### 4. Charts Module (`charts.py`)

**Purpose:** Generate visual analytics

**Class:** `ChartGenerator`

**Chart Types:**

1. **Expense Pie Chart**
   ```python
   generate_expense_pie_chart(expenses_by_category)
   # Shows percentage distribution of expenses
   ```

2. **50/30/20 Breakdown Chart**
   ```python
   generate_50_30_20_chart(breakdown_data)
   # Visualizes budget allocation
   ```

3. **Monthly Trend Line Chart**
   ```python
   generate_monthly_trend(monthly_data)
   # Shows income/expense trends over time
   ```

**Technical Implementation:**
- Uses Matplotlib for chart generation
- Returns BytesIO objects for Kivy Image widgets
- Custom color schemes matching app theme
- Optimized for mobile-sized displays

---

### 5. Analyzer Module (`analyzer.py`)

**Purpose:** Advanced financial analysis

**Key Functions:**

1. **Spending Pattern Detection**
   - Identifies recurring expenses
   - Detects unusual spending
   - Calculates average transaction sizes

2. **Budget Deviation Analysis**
   - Compares actual vs. planned spending
   - Highlights over-budget categories
   - Provides corrective recommendations

3. **Trend Analysis**
   - Month-over-month comparisons
   - Seasonal pattern recognition
   - Expense growth rate calculation

---

## 🗄️ DATABASE DESIGN

### Schema Overview

```sql
-- Users Table
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    email TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Transactions Table
CREATE TABLE transactions (
    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    transaction_type TEXT NOT NULL CHECK(transaction_type IN ('income', 'expense')),
    description TEXT,
    date TEXT NOT NULL,
    time TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Indexes for Performance
CREATE INDEX idx_user_transactions ON transactions(user_id);
CREATE INDEX idx_transaction_date ON transactions(date);
CREATE INDEX idx_transaction_type ON transactions(transaction_type);
CREATE INDEX idx_transaction_category ON transactions(category);
```

### Table Relationships

```
users (1) ──────── (N) transactions
  │                        │
  │ user_id (PK)          │ user_id (FK)
  │                        │ transaction_id (PK)
  └────────────────────────┘
```

### Data Types & Constraints

| Column | Type | Constraints | Purpose |
|--------|------|-------------|---------|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique user identifier |
| `username` | TEXT | UNIQUE, NOT NULL | Login credential |
| `password_hash` | TEXT | NOT NULL | Bcrypt hashed password |
| `email` | TEXT | NULLABLE | Optional contact info |
| `amount` | REAL | NOT NULL, > 0 | Transaction amount |
| `transaction_type` | TEXT | CHECK constraint | 'income' or 'expense' |
| `date` | TEXT | NOT NULL | Format: YYYY-MM-DD |
| `time` | TEXT | NOT NULL | Format: HH:MM:SS |

### Sample Data

```sql
-- Sample User
INSERT INTO users (username, password_hash, email) VALUES
('john_doe', '$2b$12$...', 'john@example.com');

-- Sample Transactions
INSERT INTO transactions (user_id, amount, category, transaction_type, description, date, time) VALUES
(1, 50000.00, 'Salary', 'income', 'Monthly salary', '2025-10-01', '09:00:00'),
(1, 15000.00, 'Rent', 'expense', 'House rent', '2025-10-02', '10:30:00'),
(1, 5000.00, 'Groceries', 'expense', 'Monthly groceries', '2025-10-05', '18:45:00');
```

---

## 🔄 DATA FLOW DIAGRAMS

### Level 0 DFD (Context Diagram)

```
┌─────────────┐
│    User     │
└──────┬──────┘
       │
       │ Login Credentials
       │ Transaction Data
       │ Query Requests
       ├──────────────────────────────────────┐
       │                                      │
       ▼                                      ▼
┌──────────────────────┐              ┌──────────────────┐
│   AstraFin System    │◄────────────►│  SQLite Database │
│  (Financial Manager) │              │   (Data Store)   │
└──────────┬───────────┘              └──────────────────┘
           │
           │ Dashboard Data
           │ Reports & Charts
           │ AI Suggestions
           │
           ▼
    ┌─────────────┐
    │    User     │
    └─────────────┘
```

### Level 1 DFD (System Processes)

```
                        ┌─────────────┐
                        │    User     │
                        └──────┬──────┘
                               │
        ┌──────────────────────┼──────────────────────┐
        │                      │                      │
        ▼                      ▼                      ▼
┌───────────────┐      ┌──────────────┐      ┌──────────────┐
│   P1: User    │      │  P2: Trans-  │      │  P3: Report  │
│  Authenti-    │      │   action     │      │  Generation  │
│   cation      │      │  Management  │      │              │
└───────┬───────┘      └──────┬───────┘      └──────┬───────┘
        │                     │                      │
        ▼                     ▼                      ▼
    ┌────────────────────────────────────────────────────┐
    │                                                    │
    │          D1: SQLite Database (astrafin.db)        │
    │          - users table                             │
    │          - transactions table                      │
    │                                                    │
    └────────────────────────────────────────────────────┘
                               │
                               ▼
                        ┌──────────────┐
                        │ P4: Analytics│
                        │   & AI       │
                        │  Processing  │
                        └──────┬───────┘
                               │
                               ▼
                        ┌─────────────┐
                        │    User     │
                        └─────────────┘
```

### Level 2 DFD (Detailed Transaction Processing)

```
User Input
    │
    ▼
┌─────────────────────┐
│ 2.1: Validate Input │
│ - Amount > 0        │
│ - Category exists   │
│ - Type valid        │
└──────────┬──────────┘
           │ Valid Data
           ▼
┌─────────────────────┐
│ 2.2: Process        │
│     Transaction     │
│ - Add timestamp     │
│ - Calculate balance │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ 2.3: Store in DB    │
│ - INSERT query      │
│ - Commit            │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ 2.4: Update UI      │
│ - Refresh dashboard │
│ - Show success      │
└──────────┬──────────┘
           │
           ▼
    User Feedback
```

---

## 📊 ER DIAGRAM

### Entity-Relationship Model

```
┌──────────────────────────────────────────────────────────┐
│                         USERS                            │
├──────────────────────────────────────────────────────────┤
│ PK  │ id               INTEGER                           │
│     │ username         TEXT (UNIQUE)                     │
│     │ password_hash    TEXT                              │
│     │ email            TEXT (NULLABLE)                   │
│     │ created_at       TIMESTAMP                         │
└──────────────┬───────────────────────────────────────────┘
               │
               │ 1
               │
               │ HAS
               │
               │ N
               ▼
┌─────────────────────────────────────────────────────────┐
│                     TRANSACTIONS                        │
├─────────────────────────────────────────────────────────┤
│ PK  │ transaction_id   INTEGER                          │
│ FK  │ user_id          INTEGER ─────────┐               │
│     │ amount           REAL             │               │
│     │ category         TEXT             │ REFERENCES    │
│     │ transaction_type TEXT (CHECK)     │ users(id)     │
│     │ description      TEXT             │               │
│     │ date             TEXT (YYYY-MM-DD)│               │
│     │ time             TEXT (HH:MM:SS)  │               │
│     │ created_at       TIMESTAMP        │               │
└─────────────────────────────────────────┴───────────────┘
```

### Cardinality & Relationships

**Relationship:** Users to Transactions
- **Type:** One-to-Many (1:N)
- **Participation:** 
  - Users: Total (can exist without transactions)
  - Transactions: Partial (must belong to a user)
- **Cascade:** DELETE CASCADE (deleting user removes all transactions)

### Extended ER Features

```
┌─────────────────┐
│     USERS       │
└────────┬────────┘
         │
         │ (Specialization)
         ├──────────────┬──────────────┐
         │              │              │
    ┌────▼────┐   ┌────▼────┐   ┌────▼────┐
    │ Regular │   │ Premium │   │  Admin  │
    │  User   │   │  User   │   │  User   │
    └─────────┘   └─────────┘   └─────────┘
```

*(Note: Specialization not yet implemented - future enhancement)*

---

## ⏱️ TIME SERIES ANALYSIS

### Transaction Time Series Model

```
Time Dimension:
├── Year (2025, 2026, ...)
│   ├── Month (January - December)
│   │   ├── Week (Week 1-5)
│   │   │   ├── Day (1-31)
│   │   │   │   └── Time (HH:MM:SS)
```

### Temporal Queries

**1. Monthly Aggregation**
```sql
SELECT 
    strftime('%Y-%m', date) as month,
    SUM(CASE WHEN transaction_type = 'income' THEN amount ELSE 0 END) as income,
    SUM(CASE WHEN transaction_type = 'expense' THEN amount ELSE 0 END) as expenses
FROM transactions
WHERE user_id = ?
GROUP BY month
ORDER BY month DESC;
```

**2. Daily Spending Pattern**
```sql
SELECT 
    strftime('%w', date) as day_of_week,
    AVG(amount) as avg_spending
FROM transactions
WHERE user_id = ? AND transaction_type = 'expense'
GROUP BY day_of_week;
```

**3. Category Trends Over Time**
```sql
SELECT 
    category,
    date,
    SUM(amount) OVER (
        PARTITION BY category 
        ORDER BY date 
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) as rolling_7day_sum
FROM transactions
WHERE user_id = ? AND transaction_type = 'expense';
```

### Time Series Visualization

```
Monthly Income vs Expenses

₹60K │                                    ╭─ Income
     │                              ╭────╯
₹50K │                        ╭────╯
     │                  ╭────╯
₹40K │            ╭────╯
     │      ╭────╯
₹30K │╭────╯
     │                ╱╲    ╱╲          ╱─ Expenses
₹20K │           ╱╲  ╱  ╲  ╱  ╲    ╱╲  ╱
     │      ╱╲  ╱  ╲╱    ╲╱    ╲  ╱  ╲╱
₹10K │ ╱╲  ╱  ╲╱                ╲╱
     │╱  ╲╱
  ₹0 └────┴────┴────┴────┴────┴────┴────
     Jan  Feb  Mar  Apr  May  Jun  Jul
```

---

## 🏛️ ARCHITECTURAL DIAGRAMS

### 1. Layered Architecture

```
┌────────────────────────────────────────────────────────────┐
│                  PRESENTATION LAYER                        │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              Kivy/KivyMD Framework                  │   │
│  │  • MDScreen (Base class for all screens)            │   │
│  │  • MDLabel, MDTextField, MDButton (UI Widgets)      │   │
│  │  • MDCard, MDBoxLayout (Layout Containers)          │   │
│  └─────────────────────────────────────────────────────┘   │
│                           ▲                                │
│                           │ Widget Events                  │
│                           │                                │
└───────────────────────────┼────────────────────────────────┘
                            │
┌───────────────────────────┼────────────────────────────────┐
│                  APPLICATION LAYER                         │
│                           ▼                                │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              Screen Controllers                     │   │
│  │  • LoginScreen.login()                              │   │
│  │  • SignupScreen.signup()                            │   │
│  │  • DashboardScreen.load_dashboard_data()            │   │
│  │  • ReportsScreen.load_reports()                     │   │
│  │  • TransactionHistoryScreen.load_transactions()     │   │
│  └─────────────────────────────────────────────────────┘   │
│                           │                                │
│                           ▼                                │
│  ┌─────────────────────────────────────────────────────┐   │
│  │           Business Logic Services                   │   │
│  │  • FinancialAdvisor (AI)                            │   │
│  │  • ChartGenerator (Visualization)                   │   │
│  │  • Analyzer (Calculations)                          │   │
│  └─────────────────────────────────────────────────────┘   │
└───────────────────────────┼────────────────────────────────┘
                            │
┌───────────────────────────┼────────────────────────────────┐
│                   DATA ACCESS LAYER                        │
│                           ▼                                │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              DatabaseManager                        │   │
│  │  • User CRUD Operations                             │   │
│  │  • Transaction CRUD Operations                      │   │
│  │  • Query Builder & Executor                         │   │
│  └─────────────────────────────────────────────────────┘   │
└───────────────────────────┼────────────────────────────────┘
                            │
┌───────────────────────────┼────────────────────────────────┐
│                   PERSISTENCE LAYER                        │
│                           ▼                                │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              SQLite Database Engine                 │   │
│  │  • Connection Pool                                  │   │
│  │  • Transaction Management                           │   │
│  │  • Query Optimization                               │   │
│  └─────────────────────────────────────────────────────┘   │
│                           │                                │
│                           ▼                                │
│  ┌─────────────────────────────────────────────────────┐   │
│  │         File System (astrafin.db)                   │   │
│  │  Location: ~/.astrafin/astrafin.db                  │   │
│  └─────────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────────┘
```

### 2. Component Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    AstraFin Application                     │
│                                                             │
│  ┌────────────────┐         ┌────────────────┐              │
│  │   main.py      │         │  database.py   │              │
│  │  (Entry Point) │────────▶│  (Data Layer)  │             │
│  └────────────────┘         └────────┬───────┘              │
│          │                            │                     │
│          │                            │ uses                │
│          │                            ▼                     │
│          │                   ┌──────────────┐               │
│          │                   │ SQLite3 API  │               │
│          │                   └──────────────┘               │
│          │                                                  │
│          ├──────────────┐                                   │
│          │              │                                   │
│          ▼              ▼                                   │
│  ┌──────────────┐  ┌──────────────┐                         │
│  │ai_suggester  │  │  charts.py   │                         │
│  │    .py       │  │ (Matplotlib) │                         │
│  └──────────────┘  └──────────────┘                         │
│          │              │                                   │
│          └──────┬───────┘                                   │
│                 │                                           │
│                 ▼                                           │
│         ┌──────────────┐                                    │
│         │ analyzer.py  │                                    │
│         │ (Analytics)  │                                    │
│         └──────────────┘                                    │
│                                                             │
│  External Dependencies:                                     │
│  • KivyMD 1.1.1                                             │
│  • Matplotlib 3.8+                                          │
│  • Passlib (bcrypt)                                         │
└─────────────────────────────────────────────────────────────┘
```

### 3. Deployment Diagram

```
┌────────────────────────────────────────────────────────────┐
│               User's Computer (Client Machine)             │
│                                                            │
│  ┌──────────────────────────────────────────────────────┐ │
│  │         Operating System (Windows/Mac/Linux)         │ │
│  │                                                       │ │
│  │  ┌─────────────────────────────────────────────────┐│ │
│  │  │          Python Runtime Environment 3.8+        ││ │
│  │  │                                                  ││ │
│  │  │  ┌────────────────────────────────────────────┐││ │
│  │  │  │       AstraFin Application                 │││ │
│  │  │  │                                             │││ │
│  │  │  │  • main.py (executed)                      │││ │
│  │  │  │  • All modules loaded in memory            │││ │
│  │  │  │  • KivyMD window created                   │││ │
│  │  │  └────────────────────────────────────────────┘││ │
│  │  └─────────────────────────────────────────────────┘│ │
│  └──────────────────────────────────────────────────────┘ │
│                                                            │
│  ┌──────────────────────────────────────────────────────┐ │
│  │              File System Storage                      │ │
│  │                                                       │ │
│  │  📁 C:\Users\[username]\.astrafin\                  │ │
│  │     └── 📄 astrafin.db (SQLite database)            │ │
│  │                                                       │ │
│  │  📁 C:\Users\[username]\AstraFin_Exports\           │ │
│  │     ├── 📄 transactions_20251014_143022.csv         │ │
│  │     └── 📄 financial_report_20251014_143045.pdf     │ │
│  └──────────────────────────────────────────────────────┘ │
│                                                            │
└────────────────────────────────────────────────────────────┘

Note: No network/internet connection required
      All operations are local and offline
```

### 4. Sequence Diagram - Add Transaction Flow

```
User       LoginScreen   DashboardScreen   DatabaseManager   SQLite
 │              │               │                 │             │
 │  Click FAB   │               │                 │             │
 │─────────────────────────────▶│                 │             │
 │              │               │                 │             │
 │              │         Open Dialog             │             │
 │              │               │                 │             │
 │  Fill Form   │               │                 │             │
 │─────────────────────────────▶│                 │             │
 │              │               │                 │             │
 │  Click ADD   │               │                 │             │
 │─────────────────────────────▶│                 │             │
 │              │               │                 │             │
 │              │          Validate Input         │             │
 │              │               │                 │             │
 │              │         add_transaction()       │             │
 │              │               │────────────────▶│             │
 │              │               │                 │             │
 │              │               │            INSERT INTO        │
 │              │               │            transactions       │
 │              │               │                 │────────────▶│
 │              │               │                 │             │
 │              │               │                 │   COMMIT    │
 │              │               │                 │◀────────────│
 │              │               │                 │             │
 │              │               │◀────────────────│             │
 │              │               │   Success       │             │
 │              │               │                 │             │
 │              │         Close Dialog            │             │
 │              │         Refresh Dashboard       │             │
 │              │               │                 │             │
 │  See Update  │               │                 │             │
 │◀─────────────────────────────│                 │             │
 │              │               │                 │             │
```

---

## 💻 TECHNOLOGY STACK

### Programming Languages
- **Python 3.8+** - Core application language
- **SQL** - Database queries

### Frameworks & Libraries

| Category | Technology | Version | Purpose |
|----------|-----------|---------|---------|
| **UI Framework** | KivyMD | 1.1.1 | Modern Material Design UI |
| | Kivy | 2.3.0 | Cross-platform GUI framework |
| **Database** | SQLite3 | Built-in | Local data persistence |
| **Security** | Passlib | 1.7.4 | Password hashing |
| | Bcrypt | 3.2.0 | Cryptographic hashing |
| **Data Visualization** | Matplotlib | 3.8+ | Chart generation |
| **Testing** | unittest | Built-in | Unit testing framework |
| **Utilities** | datetime | Built-in | Date/time operations |
| | os | Built-in | File system operations |

### Development Tools
- **IDE:** PyCharm, VS Code, or any Python IDE
- **Version Control:** Git
- **Package Manager:** pip
- **Build Tool:** Buildozer (for Android)

### Design Patterns Used
1. **MVC (Model-View-Controller)**
   - Model: database.py
   - View: Screen classes in main.py
   - Controller: Screen methods and event handlers

2. **Singleton Pattern**
   - Database connection management
   - AI suggester instance

3. **Factory Pattern**
   - Chart generation
   - Widget creation

4. **Observer Pattern**
   - UI updates on data changes
   - Event-driven architecture

---

## 🚀 INSTALLATION & SETUP

### Prerequisites

```bash
# Check Python version (must be 3.8 or higher)
python --version

# Expected output: Python 3.8.x or higher
```

### Installation Steps

#### Method 1: Automated Installation (Windows)

```cmd
# 1. Download the project
# 2. Navigate to project directory
cd "D:\Ivin\MCA\Sem3\ECP Project\AstraFin"

# 3. Run the installer
install_dependencies.bat

# 4. Launch the application
run_app.bat
```

#### Method 2: Manual Installation (All Platforms)

```bash
# 1. Clone or download the repository
cd AstraFin

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the application
python main.py
```

### Requirements.txt Contents

```txt
kivy==2.3.0
kivymd==1.1.1
matplotlib==3.8.0
passlib==1.7.4
bcrypt==3.2.0
reportlab==4.0.0
pillow==10.0.0
```

### First-Time Setup

1. **Launch Application**
   ```bash
   python main.py
   ```

2. **Create Account**
   - Click "Sign Up"
   - Enter username (min 3 chars)
   - Enter password (min 6 chars)
   - Optional: Enter email
   - Click "SIGN UP"

3. **Login**
   - Enter credentials
   - Click "LOGIN"

4. **Add First Transaction**
   - Click the "+" button (FAB)
   - Enter amount
   - Select or type category
   - Choose date/time
   - Click "ADD INCOME" or "ADD EXPENSE"

### Troubleshooting

**Issue:** `ModuleNotFoundError: No module named 'kivy'`
**Solution:**
```bash
pip install kivy kivymd
```

**Issue:** Database not found
**Solution:** The database is created automatically on first run at:
- Windows: `C:\Users\[username]\.astrafin\astrafin.db`
- Linux/Mac: `~/.astrafin/astrafin.db`

**Issue:** Charts not displaying
**Solution:**
```bash
pip install matplotlib pillow
```

---

## 📚 USER MANUAL

### Getting Started

#### 1. Creating an Account

```
Step 1: Launch AstraFin
Step 2: Click "Don't have an account? Sign Up"
Step 3: Fill in the registration form:
        - Username: Your chosen username (min 3 characters)
        - Email: Optional email address
        - Password: Secure password (min 6 characters)
        - Confirm Password: Retype password
Step 4: Click "SIGN UP"
Step 5: On success, click OK and return to login
```

#### 2. Logging In

```
Step 1: Enter your username
Step 2: Enter your password
Step 3: Click "LOGIN"
Step 4: You'll be redirected to the Dashboard
```

#### 3. Understanding the Dashboard

**Dashboard Components:**

1. **Top Bar**
   - Title: "Dashboard"
   - Reports Icon: Navigate to analytics
   - History Icon: View all transactions
   - Logout Icon: Sign out

2. **Monthly Summary Cards**
   - **Income Card (Green):** Total income for current month
   - **Expenses Card (Red):** Total expenses for current month
   - **Net Balance Card (Blue):** Income - Expenses

3. **50/30/20 Budget Section**
   - **Needs Card:** Essential expenses (rent, utilities, groceries)
   - **Wants Card:** Discretionary spending (entertainment, dining)
   - **Savings Card:** Remaining balance after expenses

4. **Recent Transactions**
   - List of last 10 transactions
   - Shows category, amount, and date

5. **FAB (Floating Action Button)**
   - Blue "+" button at bottom right
   - Quick access to add transactions

### Core Features Guide

#### Adding a Transaction

```
Step 1: Click the "+" FAB button
Step 2: Fill in the transaction form:
        
        Amount: Enter transaction amount (e.g., 5000)
        
        Category: 
        - Type a new category OR
        - Click dropdown icon to select existing
        
        Date: Default is today (YYYY-MM-DD format)
        
        Time: Default is current time (HH:MM:SS format)
        
        Description: Optional note about transaction

Step 3: Click:
        - "ADD INCOME" for income transactions
        - "ADD EXPENSE" for expense transactions

Step 4: Transaction is saved and dashboard refreshes
```

**Category Tips:**
- Recently added categories show with a star and "[NEW]" tag
- Use consistent category names for better analytics
- Common categories:
  - **Income:** Salary, Freelance, Investment, Gift
  - **Needs:** Rent, Utilities, Groceries, Healthcare, Insurance
  - **Wants:** Entertainment, Dining, Shopping, Travel, Hobbies

#### Viewing Reports & Analytics

```
Step 1: Click the "chart-bar" icon in top bar
Step 2: View the Reports & Insights screen:

        📊 Financial Health Score
        - Shows your score out of 100
        - Color-coded rating (Excellent/Good/Fair/Poor)
        - Star rating (1-5 stars)
        
        📈 Visual Analytics
        - Pie chart: Expense breakdown by category
        - Bar chart: 50/30/20 budget visualization
        
        🤖 AI Money-Saving Suggestions
        - Personalized tips based on your spending
        - 10+ intelligent recommendations

Step 3: Scroll to view all charts and suggestions
Step 4: Click back arrow to return to dashboard
```

#### Viewing Transaction History

```
Step 1: Click the "history" icon in top bar
Step 2: View the Transaction History screen:

        📋 Complete transaction table
        - Columns: Date, Type, Category, Amount, Description
        - Sortable by clicking column headers
        - Pagination: 10 transactions per page
        
Step 3: Navigate pages using pagination controls
Step 4: Click "EXPORT" to save your data
```

#### Exporting Data

**CSV Export:**
```
Step 1: On Transaction History screen, click "EXPORT"
Step 2: In dialog, click "CSV"
Step 3: File saved to: C:\Users\[username]\AstraFin_Exports\
Step 4: Success dialog shows file location
Step 5: Open with Excel, Google Sheets, etc.
```

**PDF Export:**
```
Step 1: On Transaction History screen, click "EXPORT"
Step 2: In dialog, click "PDF"
Step 3: File saved to: C:\Users\[username]\AstraFin_Exports\
Step 4: Success dialog shows file location
Step 5: Open with any PDF reader
```

### Best Practices

1. **Daily Entry**
   - Add transactions daily for accuracy
   - Use the date/time fields to record exact timing

2. **Consistent Categories**
   - Stick to a standard set of categories
   - Don't create too many similar categories

3. **Detailed Descriptions**
   - Add notes for context
   - Helps remember transaction purpose

4. **Regular Reviews**
   - Check Reports weekly
   - Follow AI suggestions
   - Adjust spending based on insights

5. **Monthly Check-ins**
   - Review 50/30/20 allocation
   - Compare month-to-month trends
   - Set goals for next month

---

## 🧪 TESTING DOCUMENTATION

### Test Coverage

**Total Test Files:** 3
**Total Test Cases:** 19+ tests

### Test Suite Structure

```
tests/
├── test_database.py        # 19 tests - Database operations
├── test_ai_suggester.py    # AI module tests
└── test_integration.py     # End-to-end tests
```

### Running Tests

```bash
# Run all tests
python -m unittest discover tests/

# Run specific test file
python tests/test_database.py -v

# Run with coverage report
python -m coverage run -m unittest discover tests/
python -m coverage report
```

### Database Test Cases (test_database.py)

#### User Management Tests (8 tests)

1. ✅ `test_create_user_success` - Valid user creation
2. ✅ `test_create_user_duplicate` - Prevents duplicate usernames
3. ✅ `test_create_user_short_username` - Validates username length
4. ✅ `test_create_user_short_password` - Validates password length
5. ✅ `test_verify_user_success` - Successful authentication
6. ✅ `test_verify_user_wrong_password` - Rejects wrong password
7. ✅ `test_verify_user_nonexistent` - Rejects non-existent user
8. ✅ `test_get_user_info` - Retrieves user information

#### Transaction Tests (7 tests)

9. ✅ `test_add_transaction_success` - Valid transaction creation
10. ✅ `test_add_transaction_negative_amount` - Rejects negative amounts
11. ✅ `test_add_transaction_invalid_type` - Validates transaction type
12. ✅ `test_get_transactions` - Retrieves user transactions
13. ✅ `test_get_transactions_with_limit` - Pagination support
14. ✅ `test_update_transaction` - Updates transaction data
15. ✅ `test_delete_transaction` - Removes transactions

#### Analytics Tests (4 tests)

16. ✅ `test_get_monthly_summary` - Monthly income/expense aggregation
17. ✅ `test_get_category_totals` - Category-wise totals
18. ✅ `test_get_total_balance` - Overall balance calculation
19. ✅ `test_get_unique_categories` - Unique category extraction

### Test Results

```
$ python tests/test_database.py -v

test_add_transaction_invalid_type ... ok
test_add_transaction_negative_amount ... ok
test_add_transaction_success ... ok
test_create_user_duplicate ... ok
test_create_user_short_password ... ok
test_create_user_short_username ... ok
test_create_user_success ... ok
test_delete_transaction ... ok
test_get_category_totals ... ok
test_get_monthly_summary ... ok
test_get_total_balance ... ok
test_get_transactions ... ok
test_get_transactions_with_limit ... ok
test_get_unique_categories ... ok
test_get_user_info ... ok
test_update_transaction ... ok
test_verify_user_nonexistent ... ok
test_verify_user_success ... ok
test_verify_user_wrong_password ... ok

----------------------------------------------------------------------
Ran 19 tests in 6.574s

OK
```

### Manual Testing Checklist

**Authentication Flow:**
- [ ] User can create account with valid credentials
- [ ] Duplicate username is rejected
- [ ] Short username/password is rejected
- [ ] User can login with correct credentials
- [ ] Wrong password is rejected
- [ ] User can logout and login again

**Transaction Management:**
- [ ] User can add income transaction
- [ ] User can add expense transaction
- [ ] Negative amounts are rejected
- [ ] Category dropdown shows existing categories
- [ ] New categories are created dynamically
- [ ] Date and time are properly recorded
- [ ] Transactions appear on dashboard immediately
- [ ] Transaction history displays all transactions

**Dashboard Functionality:**
- [ ] Income card shows correct total
- [ ] Expense card shows correct total
- [ ] Net balance is calculated correctly
- [ ] 50/30/20 cards show proper categorization
- [ ] Recent transactions list updates
- [ ] Month/year is displayed correctly

**Reports & Analytics:**
- [ ] Financial health score is calculated
- [ ] Score color-coding is appropriate
- [ ] Pie chart displays expense breakdown
- [ ] 50/30/20 chart shows budget allocation
- [ ] AI suggestions are relevant and helpful

**Data Export:**
- [ ] CSV export creates valid file
- [ ] PDF export generates readable report
- [ ] Export files are saved to correct location
- [ ] Success dialog shows file path

**Error Handling:**
- [ ] Network errors are handled gracefully
- [ ] Database errors show user-friendly messages
- [ ] Empty states display helpful messages
- [ ] Form validation prevents invalid input

---

## 🔮 FUTURE ENHANCEMENTS

### Planned Features

#### Phase 1: Enhanced Functionality
1. **Recurring Transactions**
   - Auto-add monthly bills
   - Subscription tracking
   - Custom recurrence patterns

2. **Multi-Currency Support**
   - Currency selection per transaction
   - Exchange rate integration
   - Multi-currency reporting

3. **Budget Goals**
   - Set monthly budget limits
   - Category-wise budgets
   - Progress notifications

4. **Advanced Search & Filters**
   - Date range search
   - Amount range filter
   - Multi-category filter
   - Text search in descriptions

#### Phase 2: AI & Analytics
1. **Predictive Analytics**
   - Forecast future expenses
   - Anomaly detection
   - Spending pattern alerts

2. **Natural Language Processing**
   - Add transactions via text: "Spent 500 on groceries"
   - Voice input support
   - Smart category suggestion

3. **Advanced Visualizations**
   - Sankey diagrams for cash flow
   - Heatmaps for spending patterns
   - Interactive charts with drill-down

4. **Financial Insights**
   - Bill due reminders
   - Savings recommendations
   - Investment suggestions

#### Phase 3: Social & Collaboration
1. **Shared Wallets**
   - Family accounts
   - Roommate expense splitting
   - Group trip budgeting

2. **Data Sync**
   - Cloud backup (optional)
   - Multi-device sync
   - Cross-platform support

3. **Social Features**
   - Compare anonymized spending with peers
   - Community budget templates
   - Financial challenges

#### Phase 4: Integration & Automation
1. **Bank Integration**
   - Import bank statements
   - Auto-categorization of imported transactions
   - Balance reconciliation

2. **Receipt Scanning**
   - OCR for receipt text extraction
   - Automatic transaction creation from photos
   - Expense proof attachment

3. **API & Webhooks**
   - Export API for third-party tools
   - Webhook notifications
   - IFTTT integration

### Technical Improvements

1. **Performance Optimization**
   - Database indexing improvements
   - Lazy loading for large datasets
   - Caching layer for frequently accessed data

2. **Security Enhancements**
   - Two-factor authentication
   - Biometric login
   - Data encryption at rest

3. **Testing**
   - 100% code coverage
   - Performance benchmarks
   - Security audit

4. **Documentation**
   - Video tutorials
   - Interactive help system
   - Localization (multi-language support)

---

## 📝 CONCLUSION

### Project Summary

AstraFin represents a comprehensive solution to personal finance management, combining modern UI/UX principles with intelligent data analysis. The application successfully delivers:

**✅ Core Objectives Achieved:**
1. **Secure, Multi-User System** - Robust authentication with encrypted storage
2. **Intuitive Interface** - Material Design principles with dark theme
3. **Offline Functionality** - Complete independence from internet connectivity
4. **Intelligent Insights** - AI-powered suggestions based on spending patterns
5. **Data Portability** - Export capabilities in multiple formats
6. **Comprehensive Testing** - 19 unit tests ensuring reliability

**📊 Project Statistics:**
- **Total Lines of Code:** 2,500+
- **Test Coverage:** 19 unit tests (100% pass rate)
- **Modules:** 5 core modules + 3 utility modules
- **UI Screens:** 5 fully functional screens
- **Database Tables:** 2 tables with optimized indexes
- **Supported Platforms:** Windows, macOS, Linux, Android (buildozer)

### Key Achievements

1. **Architecture Excellence**
   - Clean separation of concerns (MVC pattern)
   - Modular design for easy maintenance
   - Scalable database structure

2. **User Experience**
   - Zero learning curve - intuitive design
   - Smooth animations and transitions
   - Helpful error messages and guidance

3. **Data Security**
   - Industry-standard bcrypt hashing
   - SQL injection prevention
   - Local-first architecture

4. **Performance**
   - Sub-second response times
   - Efficient database queries
   - Optimized chart generation

### Technical Learnings

**Skills Developed:**
- ✅ Advanced Python programming
- ✅ GUI development with Kivy/KivyMD
- ✅ SQLite database design and optimization
- ✅ Data visualization with Matplotlib
- ✅ Secure authentication implementation
- ✅ Unit testing and TDD practices
- ✅ Version control with Git
- ✅ Software documentation

**Challenges Overcome:**
1. **MDDataTable Integration** - Resolved compatibility issues with KivyMD versions
2. **Category Dropdown Animation** - Fixed MDTextField animation crashes
3. **Database Schema Design** - Optimized for both read and write operations
4. **AI Suggestion Algorithm** - Balanced complexity with practicality

### Impact & Value

**For Users:**
- Empowers financial literacy and responsibility
- Provides actionable insights without overwhelming complexity
- Respects privacy with offline-first approach
- Saves time with automated categorization

**For Developers:**
- Demonstrates clean code practices
- Showcases modern Python GUI development
- Provides comprehensive testing examples
- Serves as reference for similar projects

### Future Vision

AstraFin is positioned to evolve into a comprehensive financial ecosystem:

**Short Term (3-6 months):**
- Mobile app release (Android/iOS)
- Cloud backup feature (optional)
- Recurring transactions support

**Medium Term (6-12 months):**
- Bank integration for automatic imports
- Advanced AI predictions
- Multi-currency support

**Long Term (1-2 years):**
- Investment tracking
- Tax calculation assistance
- Financial planning tools

### Acknowledgments

**Technologies Used:**
- Python Software Foundation for Python
- Kivy Team for Kivy and KivyMD frameworks
- Matplotlib developers for visualization tools
- SQLite contributors for the database engine
- Passlib team for security utilities

**Inspiration:**
- Mint.com for dashboard design concepts
- YNAB (You Need A Budget) for budgeting methodology
- Personal Finance community for feature ideas

### Final Thoughts

AstraFin successfully demonstrates that personal finance management can be both powerful and accessible. By combining modern UI principles, intelligent automation, and a privacy-first approach, it provides a template for how financial software should be built in the modern era.

The project's modular architecture and comprehensive documentation ensure that it can serve as both a production-ready application and an educational resource for developers learning GUI programming, database design, and software engineering best practices.

**Mission Accomplished:** A secure, intelligent, and user-friendly personal finance manager that respects privacy while providing enterprise-grade functionality.

---

## 📞 CONTACT & SUPPORT

**Project Repository:** [GitHub Link]
**Documentation:** [Wiki Link]
**Issues & Bug Reports:** [Issue Tracker]
**Email:** [Your Email]

**License:** MIT License
**Version:** 2.1
**Last Updated:** October 14, 2025

---

**End of Documentation**

*This document is maintained as part of the AstraFin project. For the latest version, please refer to the project repository.*

