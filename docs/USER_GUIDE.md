# 📱 AstraFin User Guide

## Welcome to AstraFin - Your Personal Finance Manager! 💰

---

## 🎯 What is AstraFin?

AstraFin is a **powerful, AI-driven personal finance manager** that helps you:
- 📊 Track income and expenses
- 💡 Follow the 50/30/20 budget rule
- 🤖 Get AI-powered money-saving suggestions
- 📈 Visualize spending patterns
- 💰 Improve financial health

**Key Features:**
- ✅ Secure login & signup
- ✅ Beautiful dark theme interface
- ✅ 500+ transaction support
- ✅ Offline - no internet required
- ✅ AI financial advisor
- ✅ Visual charts & reports

---

## 🚀 Getting Started

### Step 1: Launch the Application

**Windows:**
```bash
python main.py
```

**The application window will appear with the login screen.**

---

### Step 2: Create Your Account

1. Click **"Don't have an account? Sign Up"**
2. Enter your details:
   - **Username:** Choose a unique username (min 3 characters)
   - **Email:** Optional but recommended
   - **Password:** Create a strong password (min 6 characters)
   - **Confirm Password:** Re-enter your password
3. Click **"SIGN UP"**
4. You'll see a success message!

**Example:**
```
Username: john_doe
Email: john@example.com (optional)
Password: SecurePass123
Confirm Password: SecurePass123
```

---

### Step 3: Login

1. Enter your **username**
2. Enter your **password**
3. Click **"LOGIN"**

You'll be taken to the **Dashboard**! 🎉

---

## 🏠 Dashboard Overview

The dashboard is your financial command center!

### Top Bar:
- **⚡ Dashboard** - You are here
- **📊 Chart Icon** - View reports (click to navigate)
- **🚪 Logout Icon** - Sign out (red button)

### Main Content:

#### 1. **Month Display**
Shows current month and year (e.g., "October 2025")

#### 2. **Balance Cards (Row of 2)**

**Income Card** (Green):
- Shows total income for the month
- Example: ₹50,000.00

**Expenses Card** (Red):
- Shows total expenses for the month
- Example: ₹30,000.00

#### 3. **Net Balance Card** (Blue):
- Shows your surplus or deficit
- **Green text** = Surplus (good!)
- **Red text** = Deficit (needs attention)
- Example: ₹20,000.00

---

### 💡 50/30/20 Budget Rule Section

This shows how your spending aligns with the famous 50/30/20 rule:

#### **🏠 Needs Card (50%)** (Blue)
- **What it is:** Essential expenses (rent, groceries, utilities, healthcare, transportation)
- **Target:** 50% of your income
- **Shows:**
  - Actual amount spent: ₹25,000
  - Target amount: ₹25,000 (50% of income)
  - Percentage: 50.0%
- **Color Coding:**
  - 🔵 Blue: On target or under
  - 🟠 Orange: Slightly over (55-60%)
  - 🔴 Red: Significantly over (>60%)

#### **🎮 Wants Card (30%)** (Teal/Green)
- **What it is:** Discretionary spending (entertainment, dining out, shopping, hobbies)
- **Target:** 30% of your income
- **Shows:**
  - Actual amount spent: ₹10,000
  - Target amount: ₹15,000 (30% of income)
  - Percentage: 20.0%
- **Color Coding:**
  - 🟢 Green: On target or under
  - 🟠 Orange: Slightly over (35-40%)
  - 🔴 Red: Significantly over (>40%)

#### **💰 Savings Card (20%)** (Green)
- **What it is:** Money left over for savings, investments, emergency fund
- **Target:** 20% of your income
- **Shows:**
  - Actual amount saved: ₹15,000
  - Target amount: ₹10,000 (20% of income)
  - Percentage: 30.0%
- **Color Coding:**
  - 🟢 Green: Meeting or exceeding target (>15%)
  - 🟠 Orange: Below target (10-15%)
  - 🔴 Red: Critically low (<10%)

---

### 📋 Recent Transactions

- Lists your last 10 transactions
- Shows: Category, Amount, Date
- Example: "Groceries: ₹2,000.00 (2025-10-13)"

---

### ➕ Add Transaction Button

**Big blue "+" button** at bottom right corner
- Click to add new income or expense
- Always accessible on dashboard

---

## 💸 Adding Transactions

### Step 1: Click the "+" Button

### Step 2: Fill in Details

**Dialog Box Appears:**

1. **Amount** (Required)
   - Enter the transaction amount
   - Numbers only (no currency symbols)
   - Example: 5000

2. **Category** (Required)
   - Name the category
   - Examples:
     - Income: "Salary", "Freelance", "Investment", "Gift"
     - Expenses: "Groceries", "Rent", "Entertainment", "Transportation", "Shopping"

3. **Description** (Optional)
   - Add notes about this transaction
   - Example: "Monthly grocery shopping at Supermarket"

### Step 3: Choose Transaction Type

- Click **"ADD EXPENSE"** for expenses (money spent)
- Click **"ADD INCOME"** for income (money received)
- Click **"CANCEL"** to close without saving

### Example Transaction:

**Scenario:** You received your monthly salary

```
Amount: 50000
Category: Salary
Description: October salary payment
[Click: ADD INCOME]
```

**Scenario:** You bought groceries

```
Amount: 3000
Category: Groceries
Description: Weekly grocery shopping
[Click: ADD EXPENSE]
```

---

## 📊 Viewing Reports

### Step 1: Navigate to Reports

Click the **📊 chart icon** in the top-right corner of the dashboard

---

### Reports Screen Layout:

#### 1. **💎 Financial Health Score**

Shows your overall financial health on a scale of 0-100

**Score Breakdown:**
- **85-100:** Excellent ⭐⭐⭐⭐⭐
- **70-84:** Good ⭐⭐⭐⭐
- **50-69:** Fair ⭐⭐⭐
- **30-49:** Needs Improvement ⭐⭐
- **0-29:** Critical ⭐

**What affects your score:**
- Savings rate (40 points)
- 50/30/20 adherence (30 points)
- Spending diversity (15 points)
- Positive balance (15 points)

---

#### 2. **📈 Visual Analytics**

**Charts displayed:**

**A) Expense Distribution Pie Chart**
- Shows how your expenses are divided across categories
- Each category has a different color
- Percentages shown for each slice
- Larger slices = more spending in that category

**Example:**
```
🟢 Groceries: 25% (₹7,500)
🔵 Rent: 50% (₹15,000)
🟡 Entertainment: 15% (₹4,500)
🟠 Transportation: 10% (₹3,000)
```

**B) 50/30/20 Comparison Chart**
- Left side: Bar chart comparing ideal vs actual percentages
- Right side: Pie chart showing your actual spending distribution
- Helps you see if you're on track with the budget rule

---

#### 3. **🤖 AI Money-Saving Suggestions**

Personalized recommendations based on YOUR data!

**Example Suggestions:**

1. "👍 Good balance: You're spending 60% of your income. Aim to save 20% or more."

2. "📊 Your NEEDS spending is 55% (ideal: 50%). Try to reduce by ₹2,500."

3. "🎯 Your WANTS spending is 35% (ideal: 30%). Cut back by ₹2,500 on entertainment and dining."

4. "💰 Your savings are 10% (ideal: 20%). Try to save ₹5,000 more."

5. "📌 'Groceries' is your biggest expense at ₹8,000 (26.7%). Look for ways to optimize."

6. "🛡️ Build an emergency fund of ₹180,000 (6 months of expenses) for financial security."

7. "💎 You have ₹12,000 surplus. Consider investing in: SIP mutual funds, PPF, or ELSS funds."

8. "💡 Pro Tip: Implement a 24-hour rule - wait 24 hours before making non-essential purchases."

9. "🎉 Great job! You have a surplus of ₹12,000. Keep up the good financial habits!"

10. "✅ Your NEEDS spending is 48% - within ideal range (50%)."

---

### Returning to Dashboard

Click the **← back arrow** icon in the top-left corner

---

## 🎓 Understanding the 50/30/20 Rule

### What is it?

A simple budgeting guideline that says:
- **50%** of income → **Needs** (essentials)
- **30%** of income → **Wants** (nice-to-haves)
- **20%** of income → **Savings** (future)

### How AstraFin Helps:

1. **Automatic Categorization**
   - AstraFin intelligently categorizes your expenses
   - Based on keywords and patterns
   - You can always recategorize if needed

2. **Visual Feedback**
   - Color-coded cards show if you're on track
   - Percentages calculated automatically
   - Target amounts displayed clearly

3. **Actionable Insights**
   - AI tells you exactly how much to adjust
   - Suggests specific categories to cut
   - Provides alternative approaches

---

## 🔐 Security & Privacy

### Your Data is Safe!

✅ **Password Protection:** Bcrypt hashing (military-grade)
✅ **Local Storage:** Data stored only on YOUR computer
✅ **No Internet Required:** Works completely offline
✅ **No Tracking:** We don't collect any data
✅ **User Isolation:** Each user's data is separate

### Where is My Data Stored?

**Database Location:**
- Windows: `C:\Users\<YourName>\.astrafin\astrafin.db`
- The folder is hidden (starts with a dot)
- Only you have access to it

---

## 💡 Tips for Best Results

### 1. **Track Everything**
- Add all income sources
- Don't skip small expenses
- Daily tracking is ideal

### 2. **Use Descriptive Categories**
- Be specific: "Groceries" not just "Food"
- Consistent naming: Always use "Groceries", not sometimes "Grocery"
- Create subcategories: "Dining Out", "Fast Food", "Restaurants"

### 3. **Add Descriptions**
- Helps you remember later
- Useful for tax purposes
- Makes reports more meaningful

### 4. **Check Reports Weekly**
- Review AI suggestions
- Adjust spending based on insights
- Track progress toward goals

### 5. **Follow the 50/30/20 Rule**
- Start gradually
- Focus on one category at a time
- Celebrate small wins!

---

## 🎯 Common Use Cases

### Scenario 1: Monthly Budget Planning

**Steps:**
1. Add your monthly income (salary, freelance, etc.)
2. Add fixed expenses (rent, utilities, insurance)
3. Track variable expenses daily (groceries, entertainment)
4. Check dashboard weekly
5. Review reports monthly
6. Adjust spending based on AI suggestions

---

### Scenario 2: Saving for a Goal

**Example: Save ₹50,000 in 6 months**

1. **Set Target Savings:** 20% of income = ₹10,000/month
2. **Track Progress:** Dashboard shows monthly savings
3. **Follow AI Tips:** Cut wants spending by suggested amounts
4. **Monitor Health Score:** Aim for 85+ score
5. **Celebrate Milestones:** Track cumulative savings

---

### Scenario 3: Reducing Debt

1. **Track Debt Payments:** Add as expense category "Debt Payment"
2. **Monitor Debt Ratio:** AI will warn if debt >40% of income
3. **Follow Suggestions:** AI will recommend debt reduction strategies
4. **Increase Income:** Track side hustles separately
5. **Celebrate Progress:** Watch debt percentage decrease

---

## 🐛 Troubleshooting

### Problem: "Can't Login"
**Solution:**
- Check username spelling (case-sensitive)
- Verify password is correct
- If forgotten, contact admin (password reset feature coming soon)

### Problem: "Transactions Not Showing"
**Solution:**
- Ensure you clicked "ADD EXPENSE" or "ADD INCOME"
- Check if you're viewing the correct month
- Refresh dashboard (logout and login again)

### Problem: "Charts Not Loading"
**Solution:**
- Ensure you have at least one expense
- Wait a moment for chart generation
- Check internet connection (for first-time chart rendering)

### Problem: "Financial Health Score is 0"
**Solution:**
- Add at least one income transaction
- Add at least one expense transaction
- Score will update automatically

---

## 📊 Sample Monthly Budget

Here's an example to get you started:

**Monthly Income: ₹50,000**

### Needs (₹25,000 - 50%):
- Rent: ₹15,000
- Groceries: ₹5,000
- Utilities: ₹2,000
- Transportation: ₹3,000

### Wants (₹15,000 - 30%):
- Entertainment: ₹5,000
- Dining Out: ₹4,000
- Shopping: ₹3,000
- Hobbies: ₹3,000

### Savings (₹10,000 - 20%):
- Emergency Fund: ₹5,000
- Investment: ₹3,000
- Debt Repayment: ₹2,000

**Result:** Balanced budget with 20% savings! 🎉

---

## 🌟 Advanced Features (Coming Soon)

- 📅 Bill reminders
- 📸 Receipt scanning
- 💳 Bank account linking
- 🌐 Cloud backup
- 📱 Mobile app version
- 👨‍👩‍👧‍👦 Family account sharing

---

## ❓ FAQ

**Q: Is my data secure?**
A: Yes! Data is encrypted and stored locally on your device only.

**Q: Can I use this offline?**
A: Yes! AstraFin works completely offline.

**Q: Can I export my data?**
A: Feature coming soon! Currently data is in SQLite format.

**Q: How accurate is the AI?**
A: AI provides suggestions based on proven financial principles (50/30/20 rule, emergency fund guidelines, etc.).

**Q: Can I delete transactions?**
A: Feature coming in next update! Backend is ready.

**Q: Can multiple people use this?**
A: Yes! Each user has their own account and data is isolated.

**Q: What if I forget my password?**
A: Password reset feature coming soon. For now, create a new account or contact support.

---

## 📞 Support

Need help? Check these resources:

1. **Documentation:** `docs/` folder
2. **Code Comments:** Well-documented code
3. **Test Examples:** `tests/` folder shows usage

---

## 🎉 Conclusion

Congratulations! You're now ready to take control of your finances with AstraFin!

**Remember:**
- 📊 Track consistently
- 💡 Follow AI suggestions
- 🎯 Aim for 20% savings
- 📈 Review reports regularly
- 🏆 Celebrate progress!

**Happy Budgeting! 💰🚀**

---

**Version:** 1.0.0
**Last Updated:** October 13, 2025
**Questions?** Check the documentation or create an issue on GitHub!

