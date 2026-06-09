from datetime import date
import pandas as pd
import matplotlib.pyplot as plt


class Transaction:
    def __init__(self, amount, category, description, transaction_date=None):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = transaction_date if transaction_date else date.today()

class User:
    def __init__(self, Username, monthly_income, expense_per_month):
        self.Username = Username
        self.monthly_income = monthly_income
        self.expense_per_month = expense_per_month

class ExpenseTracker:
    def __init__(self, monthly_budget=None):
        self.transactions = []
        self.monthly_budget = monthly_budget

    def add_transaction(self, amount, category, description):
        t = Transaction(amount, category, description)
        self.transactions.append(t)
        print(f"✅ Added: {category} - Rs.{amount} ({description})")

    def show_transactions(self):
        if not self.transactions:
            print("No transactions yet!")
            return
        print("\n--- ALL TRANSACTIONS ---")
        for i, transaction in enumerate(self.transactions, 1):
            print(f"{i}. {transaction.date} | {transaction.category}: Rs.{transaction.amount} - {transaction.description}")

    def total_expenses(self):
        total = 0
        for transaction in self.transactions:
            total += transaction.amount
        return total
    
    def get_category_spending(self):
        spending = {}
        for t in self.transactions:
            if t.category in spending:
                spending[t.category] += t.amount
            else:
                spending[t.category] = t.amount
        return spending
    
    def category_summary(self):
        """Show total spent per category"""
        summary = {}
        for t in self.transactions:
            summary[t.category] = summary.get(t.category, 0) + t.amount
        
        print("\n--- Category Summary ---")
        if not summary:
            print("No expenses to summarize")
            return
        for category, total in summary.items():
            print(f"{category}: Rs.{total}")
    
    def highest_expense(self):
        if not self.transactions:
            print("No transactions to analyze")
            return None
        highest = max(self.transactions, key=lambda t: t.amount)
        print(f"💰 Highest expense: {highest.category} - Rs.{highest.amount} ({highest.description}) on {highest.date}")
        return highest
    
    def lowest_expense(self):
        if not self.transactions:
            print("No transactions to analyze")
            return None
        lowest = min(self.transactions, key=lambda t: t.amount)
        print(f"💸 Lowest expense: {lowest.category} - Rs.{lowest.amount} ({lowest.description}) on {lowest.date}")
        return lowest
    
    def filter_by_category(self, category):
        filtered = [t for t in self.transactions if t.category.lower() == category.lower()]
        if not filtered:
            print(f"No expenses found in category: {category}")
            return []
        print(f"\n--- {category} Expenses ---")
        for t in filtered:
            print(f"{t.date} | Rs.{t.amount} - {t.description}")
        print(f"Total: Rs.{sum(t.amount for t in filtered)}")
        return filtered
    
    def check_budget(self):
        if self.monthly_budget:
            total = self.total_expenses()
            if total > self.monthly_budget:
                print(f"\n⚠️ OVER BUDGET! Spent Rs.{total} / Rs.{self.monthly_budget}")
                print(f"Excess: Rs.{total - self.monthly_budget}")
            else:
                print(f"\n✅ Within budget: Rs.{total} / Rs.{self.monthly_budget}")
                print(f"Remaining: Rs.{self.monthly_budget - total}")
        else:
            print("No budget set. Use: ExpenseTracker(monthly_budget=amount)")
    
    def monthly_report(self, year, month):
        """Show expenses for specific month (e.g., 2025, 6 for June 2025)"""
        filtered = []
        for t in self.transactions:
            if t.date.year == year and t.date.month == month:
                filtered.append(t)
        
        if not filtered:
            print(f"No expenses found for {year}-{month}")
            return []
        
        print(f"\n--- Expenses for {year}-{month} ---")
        for t in filtered:
            print(f"{t.date.day}: {t.category} - Rs.{t.amount} ({t.description})")
        
        total = sum(t.amount for t in filtered)
        print(f"\nMonthly Total: Rs.{total}")
        return filtered
    
    def this_month_total(self):
        """Calculate total spending for current month"""
        today = date.today()
        total = 0
        for t in self.transactions:
            if t.date.year == today.year and t.date.month == today.month:
                total += t.amount
        print(f"\n📅 This month's spending (as of {today}): Rs.{total}")
        return total
    
    def to_dataframe(self):
        """Convert transactions to pandas DataFrame for analysis"""
        if not self.transactions:
            print("No transactions to convert")
            return pd.DataFrame()
        
        data = []
        for t in self.transactions:
            data.append({
                'Date': t.date,
                'Amount': t.amount,
                'Category': t.category,
                'Description': t.description
            })
        
        df = pd.DataFrame(data)
        print("\n--- DataFrame Created Successfully ---")
        print(df)
        return df
    
    def pandas_analysis(self):
        """Run basic analysis using pandas"""
        df = self.to_dataframe()
        if df.empty:
            print("No data to analyze")
            return
        
        print("\n" + "="*40)
        print("📊 PANDAS DATA ANALYSIS")
        print("="*40)
        print(f"📈 Average spending: Rs.{df['Amount'].mean():.2f}")
        print(f"📈 Median spending: Rs.{df['Amount'].median():.2f}")
        print(f"💰 Most spent in a day: Rs.{df['Amount'].max()}")
        print(f"💸 Least spent in a day: Rs.{df['Amount'].min()}")
        print(f"📝 Number of transactions: {len(df)}")
        print(f"📅 Date range: {df['Date'].min()} to {df['Date'].max()}")
        
        print("\n--- Spending by Category (Pandas) ---")
        category_totals = df.groupby('Category')['Amount'].sum().sort_values(ascending=False)
        for category, total in category_totals.items():
            print(f"  {category}: Rs.{total}")
        
        print("\n--- Daily Average Spending ---")
        daily_avg = df.groupby('Date')['Amount'].sum().mean()
        print(f"  Average per day with expenses: Rs.{daily_avg:.2f}")

    def plot_category_chart(self):
        df = self.to_dataframe()
        category_totals = df.groupby('Category')['Amount'].sum()
        category_totals.plot(kind='bar')
        plt.title('Spending by Category')
        plt.show()  # ← THIS LINE makes it show
        plt.savefig()

    def plot_pie_chart(self):
        df = self.to_dataframe()
        category_totals = df.groupby('Category')['Amount'].sum()
        plt.pie(category_totals, labels=category_totals.index, autopct='%1.1f%%')
        plt.title('Spending Distribution')
        plt.show()
        plt.savefig()

# ========== TESTING THE COMPLETE SYSTEM ==========

print("="*50)
print("🎯 PERSONAL EXPENSE TRACKER - COMPLETE VERSION")
print("="*50)

# Create tracker with Rs.10000 budget
my_tracker = ExpenseTracker(monthly_budget=10000)

# Add expenses
print("\n📝 ADDING EXPENSES:")
my_tracker.add_transaction(3000, "Food", "Groceries")
my_tracker.add_transaction(2000, "Transport", "Fuel")
my_tracker.add_transaction(4000, "Shopping", "Clothes")
my_tracker.add_transaction(2000, "Food", "Restaurant")
my_tracker.add_transaction(500, "Entertainment", "Movie")
my_tracker.add_transaction(1500, "Bills", "Electricity")

# Show all transactions
my_tracker.show_transactions()

# Total expenses
print(f"\n💰 TOTAL EXPENSES: Rs.{my_tracker.total_expenses()}")

# Category summary
my_tracker.category_summary()

# Highest and lowest expenses
my_tracker.highest_expense()
my_tracker.lowest_expense()

# Filter by category
my_tracker.filter_by_category("Food")

# This month's total
my_tracker.this_month_total()

# Budget check
my_tracker.check_budget()

# Monthly report (current month)
today = date.today()
my_tracker.monthly_report(today.year, today.month)

# Pandas analysis
my_tracker.pandas_analysis()



# Test with different budget scenarios
print("\n" + "="*50)
print("🔄 TESTING MULTIPLE TRACKERS")
print("="*50)

# No budget tracker
no_budget_tracker = ExpenseTracker()
no_budget_tracker.add_transaction(100, "Snacks", "Chips")
no_budget_tracker.add_transaction(200, "Drinks", "Coffee")
no_budget_tracker.check_budget()  # Will show "No budget set"

# With custom budget
strict_budget = ExpenseTracker(monthly_budget=5000)
strict_budget.add_transaction(3000, "Rent", "Monthly rent")
strict_budget.add_transaction(2000, "Food", "Groceries")
strict_budget.add_transaction(1000, "Shopping", "Books")
strict_budget.check_budget()  # Will show over budget

# Test empty tracker
empty_tracker = ExpenseTracker()
empty_tracker.show_transactions()
empty_tracker.category_summary()
empty_tracker.highest_expense()

my_tracker.plot_category_chart()
my_tracker.plot_pie_chart()


print("\n" + "="*50)
print("✅ ALL TESTS COMPLETED SUCCESSFULLY!")
print("="*50)