# COMPREHENSIVE ER DIAGRAM FOR ASTRAFIN
## Complete Entity-Relationship Model with All Entities, Attributes, and Relationships

---

## 📊 COMPLETE ER DIAGRAM SPECIFICATION

### Overview
This ER diagram represents the complete data model for AstraFin Personal Finance Manager. The system tracks users, their financial transactions, budget categories, and generates analytical insights.

---

## 🏗️ ENTITIES

### **ENTITY 1: USERS** (Strong Entity)
**Description:** Stores user account information for authentication and profile management

**Visual Representation:** Rectangle

**Attributes:**

1. **user_id** (Primary Key)
   - Type: INTEGER
   - Constraints: PRIMARY KEY, AUTOINCREMENT, NOT NULL
   - Symbol: Underlined attribute
   - Description: Unique identifier for each user

2. **username** (Candidate Key)
   - Type: TEXT
   - Constraints: UNIQUE, NOT NULL
   - Symbol: Oval with dashed underline
   - Description: Unique login username (minimum 3 characters)

3. **password_hash** (Simple Attribute)
   - Type: TEXT
   - Constraints: NOT NULL
   - Symbol: Regular oval
   - Description: Bcrypt hashed password (never stored in plain text)

4. **email** (Simple Attribute)
   - Type: TEXT
   - Constraints: UNIQUE, NULLABLE
   - Symbol: Oval with dashed border (optional attribute)
   - Description: User's email address (optional)

5. **created_at** (Derived Attribute)
   - Type: TIMESTAMP
   - Constraints: DEFAULT CURRENT_TIMESTAMP
   - Symbol: Regular oval
   - Description: Account creation timestamp

6. **last_login** (Simple Attribute)
   - Type: TIMESTAMP
   - Constraints: NULLABLE
   - Symbol: Oval with dashed border (optional attribute)
   - Description: Last login timestamp

---

### **ENTITY 2: TRANSACTIONS** (Strong Entity)
**Description:** Stores all financial transaction records including income and expenses

**Visual Representation:** Rectangle

**Attributes:**

1. **transaction_id** (Primary Key)
   - Type: INTEGER
   - Constraints: PRIMARY KEY, AUTOINCREMENT, NOT NULL
   - Symbol: Underlined attribute
   - Description: Unique identifier for each transaction

2. **user_id** (Foreign Key)
   - Type: INTEGER
   - Constraints: FOREIGN KEY, NOT NULL
   - Symbol: Oval marked with (FK)
   - Description: References users(user_id)

3. **amount** (Simple Attribute)
   - Type: REAL
   - Constraints: NOT NULL, CHECK (amount > 0)
   - Symbol: Regular oval
   - Description: Transaction amount (must be positive)

4. **category** (Simple Attribute)
   - Type: TEXT
   - Constraints: NOT NULL
   - Symbol: Regular oval
   - Description: Transaction category (e.g., Groceries, Salary, Rent)

5. **transaction_type** (Simple Attribute)
   - Type: TEXT
   - Constraints: NOT NULL, CHECK (transaction_type IN ('income', 'expense'))
   - Symbol: Regular oval with constraint notation
   - Description: Type of transaction (income or expense only)

6. **description** (Simple Attribute)
   - Type: TEXT
   - Constraints: NULLABLE
   - Symbol: Oval with dashed border (optional attribute)
   - Description: Optional transaction description/notes

7. **date** (Simple Attribute)
   - Type: DATE
   - Constraints: NOT NULL
   - Symbol: Regular oval
   - Description: Transaction date (YYYY-MM-DD format)

8. **time** (Simple Attribute)
   - Type: TEXT
   - Constraints: NULLABLE
   - Symbol: Oval with dashed border (optional attribute)
   - Description: Transaction time (HH:MM:SS format)

9. **created_at** (Derived Attribute)
   - Type: TIMESTAMP
   - Constraints: DEFAULT CURRENT_TIMESTAMP
   - Symbol: Regular oval
   - Description: Record creation timestamp

---

### **ENTITY 3: CATEGORIES** (Weak Entity - Conceptual)
**Description:** Represents unique expense/income categories per user (derived from transactions)

**Visual Representation:** Double Rectangle (Weak Entity)

**Note:** This is a conceptual entity derived from the transaction data, not a separate table in the database

**Attributes:**

1. **category_name** (Partial Key)
   - Type: TEXT
   - Constraints: NOT NULL
   - Symbol: Dashed underlined attribute
   - Description: Name of the category

2. **user_id** (Foreign Key - Part of Composite Key)
   - Type: INTEGER
   - Constraints: FOREIGN KEY, NOT NULL
   - Symbol: Oval marked with (FK)
   - Description: References users(user_id)

3. **category_type** (Discriminator Attribute)
   - Type: TEXT
   - Constraints: CHECK IN ('needs', 'wants', 'savings')
   - Symbol: Regular oval
   - Description: Budget classification (50/30/20 rule)

4. **total_amount** (Derived Attribute)
   - Type: REAL
   - Symbol: Dashed oval
   - Description: Sum of all transactions in this category

5. **transaction_count** (Derived Attribute)
   - Type: INTEGER
   - Symbol: Dashed oval
   - Description: Number of transactions in this category

---

### **ENTITY 4: MONTHLY_SUMMARY** (Weak Entity - Derived)
**Description:** Aggregated monthly financial data per user (computed view, not stored)

**Visual Representation:** Double Rectangle (Weak Entity)

**Attributes:**

1. **user_id** (Foreign Key - Part of Composite Key)
   - Type: INTEGER
   - Constraints: FOREIGN KEY, NOT NULL
   - Symbol: Oval marked with (FK)

2. **year** (Partial Key)
   - Type: INTEGER
   - Constraints: NOT NULL
   - Symbol: Dashed underlined attribute

3. **month** (Partial Key)
   - Type: INTEGER
   - Constraints: NOT NULL, CHECK (month BETWEEN 1 AND 12)
   - Symbol: Dashed underlined attribute

4. **total_income** (Derived Attribute)
   - Type: REAL
   - Symbol: Dashed oval
   - Description: Sum of all income transactions for the month

5. **total_expense** (Derived Attribute)
   - Type: REAL
   - Symbol: Dashed oval
   - Description: Sum of all expense transactions for the month

6. **net_balance** (Derived Attribute)
   - Type: REAL
   - Symbol: Dashed oval
   - Description: total_income - total_expense

7. **savings_rate** (Derived Attribute)
   - Type: REAL
   - Symbol: Dashed oval
   - Description: (net_balance / total_income) * 100

---

## 🔗 RELATIONSHIPS

### **RELATIONSHIP 1: OWNS**
**Description:** A user owns/manages their financial transactions

**Visual Representation:** Diamond shape

**Participating Entities:**
- USERS (Parent/Owner)
- TRANSACTIONS (Child/Owned)

**Relationship Type:** One-to-Many (1:N)

**Cardinality:**
- USERS side: "1" (One user)
- TRANSACTIONS side: "N" or "*" (Many transactions)

**Participation Constraints:**
- USERS: Partial Participation (single line)
  - A user can exist without transactions
- TRANSACTIONS: Total Participation (double line)
  - Every transaction must belong to a user

**Referential Integrity:**
- Foreign Key: transactions.user_id → users.user_id
- ON DELETE: CASCADE (deleting user removes all their transactions)
- ON UPDATE: CASCADE (updating user_id propagates to transactions)

**Business Rules:**
- One user can have zero to many transactions (0..*)
- Each transaction belongs to exactly one user (1..1)
- Orphaned transactions (without a user) are not allowed

---

### **RELATIONSHIP 2: CATEGORIZES** (Identifying Relationship)
**Description:** Transactions are grouped into categories for budget analysis

**Visual Representation:** Double Diamond (Identifying Relationship)

**Participating Entities:**
- USERS (Strong Entity)
- CATEGORIES (Weak Entity)

**Relationship Type:** One-to-Many (1:N)

**Cardinality:**
- USERS side: "1"
- CATEGORIES side: "N"

**Participation Constraints:**
- USERS: Partial Participation
- CATEGORIES: Total Participation (double line)

**Business Rules:**
- Categories are unique per user
- Same category name can exist for different users
- Category depends on user for existence

---

### **RELATIONSHIP 3: BELONGS_TO**
**Description:** Each transaction belongs to a specific category

**Visual Representation:** Diamond shape

**Participating Entities:**
- TRANSACTIONS
- CATEGORIES (Conceptual)

**Relationship Type:** Many-to-One (N:1)

**Cardinality:**
- TRANSACTIONS side: "N"
- CATEGORIES side: "1"

**Participation Constraints:**
- TRANSACTIONS: Total Participation (every transaction has a category)
- CATEGORIES: Partial Participation (category can exist with no recent transactions)

---

### **RELATIONSHIP 4: GENERATES**
**Description:** Transactions generate monthly summaries for analysis

**Visual Representation:** Diamond shape

**Participating Entities:**
- TRANSACTIONS
- MONTHLY_SUMMARY (Derived)

**Relationship Type:** Many-to-One (N:1)

**Cardinality:**
- TRANSACTIONS side: "N" (many transactions)
- MONTHLY_SUMMARY side: "1" (one summary per user per month)

**Participation Constraints:**
- TRANSACTIONS: Partial Participation
- MONTHLY_SUMMARY: Total Participation

---

## 🎨 COMPLETE ER DIAGRAM (Visual Representation)

### ASCII Art Representation:

```
                    ┌──────────────────────────────────────┐
                    │            USERS (Strong)            │
                    ├──────────────────────────────────────┤
                    │ PK  user_id (INTEGER)               │
                    │ UK  username (TEXT) [UNIQUE]        │
                    │     password_hash (TEXT)            │
                    │ O   email (TEXT) [NULLABLE]         │
                    │     created_at (TIMESTAMP)          │
                    │ O   last_login (TIMESTAMP)          │
                    └──────────────┬───────────────────────┘
                                   │
                                   │ 1 (owns)
                                   │
                              ┌────┴────┐
                              │  OWNS   │  (Relationship)
                              └────┬────┘
                                   │
                                   │ N (owned by)
                                   │
                    ┌──────────────▼───────────────────────┐
                    │      TRANSACTIONS (Strong)           │
                    ├──────────────────────────────────────┤
                    │ PK  transaction_id (INTEGER)        │
                    │ FK  user_id (INTEGER) ──────────────┼─┐
                    │     amount (REAL) [>0]              │ │
                    │     category (TEXT)                 │ │
                    │     transaction_type (TEXT)         │ │
                    │          [CHECK: income|expense]    │ │
                    │ O   description (TEXT)              │ │
                    │     date (DATE)                     │ │
                    │ O   time (TEXT)                     │ │
                    │     created_at (TIMESTAMP)          │ │
                    └──────────────┬───────────────────────┘ │
                                   │                         │
                                   │                         │
                REFERENCES users(user_id) ◄─────────────────┘
                ON DELETE CASCADE
                ON UPDATE CASCADE
                                   │
                                   │
                    ┌──────────────▼───────────────────────┐
                    │    CATEGORIES (Weak Entity)          │
                    ├──────────────────────────────────────┤
                    │ PK  (user_id, category_name)        │
                    │ FK  user_id (INTEGER)               │
                    │ PK  category_name (TEXT)            │
                    │     category_type (TEXT)            │
                    │          [needs|wants|savings]      │
                    │ D   total_amount (REAL)             │
                    │ D   transaction_count (INTEGER)     │
                    └──────────────────────────────────────┘
                                   ║
                                   ║ (identifying)
                                   ║
                    ┌──────────────▼───────────────────────┐
                    │   MONTHLY_SUMMARY (Weak Entity)      │
                    ├──────────────────────────────────────┤
                    │ PK  (user_id, year, month)          │
                    │ FK  user_id (INTEGER)               │
                    │ PK  year (INTEGER)                  │
                    │ PK  month (INTEGER) [1-12]          │
                    │ D   total_income (REAL)             │
                    │ D   total_expense (REAL)            │
                    │ D   net_balance (REAL)              │
                    │ D   savings_rate (REAL)             │
                    └──────────────────────────────────────┘

Legend:
PK  = Primary Key (underlined)
FK  = Foreign Key
UK  = Unique Key
O   = Optional/Nullable Attribute
D   = Derived Attribute
─── = One-to-One or One-to-Many relationship
═══ = Identifying Relationship
```

---

## 📋 DETAILED ENTITY-ATTRIBUTE MATRIX

| Entity | Attribute | Type | Key Type | Constraints | Description |
|--------|-----------|------|----------|-------------|-------------|
| **USERS** | user_id | INTEGER | PK | AUTOINCREMENT, NOT NULL | Unique user ID |
| | username | TEXT | Candidate | UNIQUE, NOT NULL | Login username |
| | password_hash | TEXT | - | NOT NULL | Bcrypt hashed password |
| | email | TEXT | - | UNIQUE, NULL | User email |
| | created_at | TIMESTAMP | - | DEFAULT NOW | Account creation |
| | last_login | TIMESTAMP | - | NULL | Last login time |
| **TRANSACTIONS** | transaction_id | INTEGER | PK | AUTOINCREMENT, NOT NULL | Transaction ID |
| | user_id | INTEGER | FK | NOT NULL | Foreign key to USERS |
| | amount | REAL | - | NOT NULL, > 0 | Transaction amount |
| | category | TEXT | - | NOT NULL | Category name |
| | transaction_type | TEXT | - | CHECK: income/expense | Transaction type |
| | description | TEXT | - | NULL | Optional description |
| | date | DATE | - | NOT NULL | Transaction date |
| | time | TEXT | - | NULL | Transaction time |
| | created_at | TIMESTAMP | - | DEFAULT NOW | Record creation |
| **CATEGORIES** | user_id | INTEGER | FK, PK | NOT NULL | Foreign key to USERS |
| | category_name | TEXT | PK | NOT NULL | Category name |
| | category_type | TEXT | - | CHECK: needs/wants/savings | Budget type |
| | total_amount | REAL | Derived | - | Sum of transactions |
| | transaction_count | INTEGER | Derived | - | Count of transactions |
| **MONTHLY_SUMMARY** | user_id | INTEGER | FK, PK | NOT NULL | Foreign key to USERS |
| | year | INTEGER | PK | NOT NULL | Year |
| | month | INTEGER | PK | 1-12 | Month |
| | total_income | REAL | Derived | - | Monthly income sum |
| | total_expense | REAL | Derived | - | Monthly expense sum |
| | net_balance | REAL | Derived | - | Income - Expense |
| | savings_rate | REAL | Derived | - | (Balance/Income)*100 |

---

## 🔍 CARDINALITY AND PARTICIPATION DETAILS

### OWNS Relationship (USERS → TRANSACTIONS)

**Cardinality:** 1:N (One-to-Many)

**Participation:**
- **USERS:** Partial (0..*)
  - Minimum: 0 transactions (new user)
  - Maximum: Unlimited transactions
  - A user can exist without any transactions
  
- **TRANSACTIONS:** Total (1..1)
  - Minimum: 1 user (mandatory)
  - Maximum: 1 user (each transaction has exactly one owner)
  - Every transaction MUST belong to a user

**Visual Notation:**
```
USERS ──────1────── OWNS ──────N────── TRANSACTIONS
      (single line)        (double line)
```

---

### CATEGORIZES Relationship (USERS → CATEGORIES)

**Cardinality:** 1:N (One-to-Many)

**Participation:**
- **USERS:** Partial (can exist without categories)
- **CATEGORIES:** Total (depends on user for existence)

**Identifying Relationship:** YES
- Categories cannot exist independently
- Category identity includes user_id

---

### BELONGS_TO Relationship (TRANSACTIONS → CATEGORIES)

**Cardinality:** N:1 (Many-to-One)

**Participation:**
- **TRANSACTIONS:** Total (every transaction has a category)
- **CATEGORIES:** Partial (category may have no active transactions)

---

## 🔐 CONSTRAINTS AND BUSINESS RULES

### Entity Constraints

**USERS:**
1. username must be unique across all users
2. username minimum length: 3 characters
3. password must be hashed using bcrypt (never plain text)
4. email must be unique if provided
5. created_at is automatically set on record creation
6. last_login updates on each successful login

**TRANSACTIONS:**
1. amount must be positive (> 0)
2. transaction_type must be either 'income' or 'expense'
3. date must be in valid YYYY-MM-DD format
4. time must be in valid HH:MM:SS format
5. user_id must reference an existing user
6. category cannot be empty

**CATEGORIES (Conceptual):**
1. Category names are unique per user (not globally)
2. Category type derived from predefined classification rules
3. total_amount is sum of all transaction amounts in category
4. transaction_count is count of transactions in category

**MONTHLY_SUMMARY (Derived):**
1. Composite key: (user_id, year, month)
2. All numeric values are computed from transactions
3. month must be between 1 and 12
4. year must be valid year (e.g., 2000-2099)

---

### Referential Integrity Constraints

**CASCADE Rules:**

1. **DELETE CASCADE on USERS → TRANSACTIONS**
   - When a user is deleted, all their transactions are automatically deleted
   - Prevents orphaned transaction records

2. **UPDATE CASCADE on USERS → TRANSACTIONS**
   - When user_id is updated (rare), it propagates to all transactions
   - Maintains referential integrity

**Foreign Key Constraints:**

```sql
FOREIGN KEY (user_id) REFERENCES users(user_id)
    ON DELETE CASCADE
    ON UPDATE CASCADE
```

---

### Domain Constraints

1. **Numeric Constraints:**
   - amount: REAL, > 0
   - year: INTEGER, BETWEEN 2000 AND 2099
   - month: INTEGER, BETWEEN 1 AND 12
   - savings_rate: REAL, BETWEEN 0 AND 100

2. **Text Constraints:**
   - transaction_type: CHECK IN ('income', 'expense')
   - category_type: CHECK IN ('needs', 'wants', 'savings')
   - username: LENGTH >= 3
   - password_hash: LENGTH = 60 (bcrypt standard)

3. **Date/Time Constraints:**
   - date: Valid DATE format (YYYY-MM-DD)
   - time: Valid TIME format (HH:MM:SS)
   - timestamps: Automatically managed by database

---

## 📊 INDEXES FOR PERFORMANCE

The following indexes are created for optimal query performance:

### Primary Key Indexes (Automatic)
1. **users.user_id** - Clustered index
2. **transactions.transaction_id** - Clustered index

### Foreign Key Indexes
3. **transactions.user_id** - For JOIN operations

### Composite Indexes
4. **idx_transactions_user_date** ON transactions(user_id, date)
   - Optimizes monthly summary queries
   - Supports date range filtering per user

5. **idx_transactions_category** ON transactions(user_id, category)
   - Optimizes category aggregation queries
   - Supports category-wise filtering

### Unique Indexes
6. **users.username** - Enforces uniqueness
7. **users.email** - Enforces uniqueness (when not null)

---

## 🎯 FUNCTIONAL DEPENDENCIES

### USERS Entity

```
user_id → username, password_hash, email, created_at, last_login
username → user_id, password_hash, email, created_at, last_login
email → user_id, username, password_hash, created_at, last_login (if not null)
```

### TRANSACTIONS Entity

```
transaction_id → user_id, amount, category, transaction_type, description, date, time, created_at
(user_id, date, time) → transaction_id (assuming no simultaneous transactions)
```

### CATEGORIES (Conceptual)

```
(user_id, category_name) → category_type, total_amount, transaction_count
```

### MONTHLY_SUMMARY (Derived)

```
(user_id, year, month) → total_income, total_expense, net_balance, savings_rate
```

---

## 🔄 NORMAL FORMS ANALYSIS

### Current Normalization Status

**USERS Table:**
- ✅ 1NF: All attributes are atomic
- ✅ 2NF: No partial dependencies (single-attribute primary key)
- ✅ 3NF: No transitive dependencies
- ✅ BCNF: All functional dependencies have superkey on left side

**TRANSACTIONS Table:**
- ✅ 1NF: All attributes are atomic
- ✅ 2NF: No partial dependencies
- ✅ 3NF: No transitive dependencies
- ✅ BCNF: Fully normalized

**Conclusion:** The database schema is in BCNF (Boyce-Codd Normal Form), ensuring minimal redundancy and optimal data integrity.

---

## 📈 ER DIAGRAM EXTENSIONS (Future Enhancements)

### Potential Additional Entities

1. **BUDGETS** (Strong Entity)
   - budget_id (PK)
   - user_id (FK)
   - category_name (FK)
   - monthly_limit (REAL)
   - start_date, end_date

2. **RECURRING_TRANSACTIONS** (Strong Entity)
   - recurrence_id (PK)
   - user_id (FK)
   - amount, category, type
   - frequency (daily/weekly/monthly)
   - next_occurrence_date

3. **FINANCIAL_GOALS** (Strong Entity)
   - goal_id (PK)
   - user_id (FK)
   - target_amount
   - deadline
   - current_progress

4. **TAGS** (Weak Entity)
   - tag_id (PK)
   - user_id (FK)
   - tag_name
   - Many-to-Many with TRANSACTIONS

---

## 🎓 SUMMARY

This ER diagram represents a **well-structured, normalized database design** for AstraFin with:

✅ **4 Core Entities:** USERS, TRANSACTIONS, CATEGORIES (conceptual), MONTHLY_SUMMARY (derived)

✅ **4 Relationships:** OWNS (1:N), CATEGORIZES (1:N), BELONGS_TO (N:1), GENERATES (N:1)

✅ **Strong Referential Integrity:** CASCADE rules prevent orphaned records

✅ **Comprehensive Constraints:** Domain, entity, and referential integrity enforced

✅ **Optimized Performance:** Strategic indexes for common query patterns

✅ **BCNF Compliance:** Minimal redundancy, maximum data integrity

✅ **Scalable Design:** Ready for future enhancements without major restructuring

---

**Document Version:** 1.0  
**Date:** October 14, 2025  
**Project:** AstraFin Personal Finance Manager

