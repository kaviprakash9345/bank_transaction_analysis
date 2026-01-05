import pandas as pd
import matplotlib.pyplot as plt

# STEP 1: LOAD DATA

df = pd.read_csv("data/transactions.csv")

print(df.head(3))
print(df.shape)


# STEP 2: UNDERSTAND DATA

print("\n--- Data Info ---")
df.info()

print("\n--- Missing Values ---")
print(df.isnull().sum())

# STEP 3: DATA CLEANING

df = df.drop_duplicates()

df['transaction_date'] = pd.to_datetime(df['transaction_date'])

text_cols = ['account_type', 'transaction_type', 'category']
for col in text_cols:
    df[col] = df[col].str.strip().str.title()

print("\n--- Invalid Amount Check ---")
print(df[df['amount'] <= 0])

# STEP 4: CREDIT vs DEBIT

credit_debit_summary = df.groupby('transaction_type')['amount'].sum()
print("\n--- Credit vs Debit ---")
print(credit_debit_summary)

# STEP 5: MONTHLY TREND

df['month'] = df['transaction_date'].dt.month_name()
monthly_trend = df.groupby('month')['amount'].sum()
print("\n--- Monthly Trend ---")
print(monthly_trend)

# STEP 6: CUSTOMER INSIGHTS

customer_total = df.groupby('customer_id')['amount'].sum().sort_values(ascending=False)
print("\n--- Top Customers ---")
print(customer_total.head(5))

avg_balance = df.groupby('customer_id')['balance'].mean().sort_values(ascending=False)
print("\n--- Average Balance ---")
print(avg_balance)

# STEP 7: CATEGORY SPENDING

category_spending = df.groupby('category')['amount'].sum().sort_values(ascending=False)
print("\n--- Category Spending ---")
print(category_spending)

category_percentage = (category_spending / category_spending.sum()) * 100
print("\n--- Category Percentage ---")
print(category_percentage.round(2))


# STEP 8: VISUALIZATIONS


credit_debit_summary.plot(kind='bar', figsize=(6,4))
plt.title("Overall Credit vs Debit Comparison")
plt.xlabel("Transaction Type")
plt.ylabel("Total Amount")
plt.tight_layout()
plt.show()

monthly_trend.plot(kind='line', marker='o', figsize=(7,4))
plt.title("Month-wise Transaction Trend")
plt.xlabel("Month")
plt.ylabel("Total Transaction Amount")
plt.grid(True)
plt.tight_layout()
plt.show()

category_spending.sort_values().plot(kind='barh', figsize=(7,4))
plt.title("Spending Distribution by Category")
plt.xlabel("Total Amount")
plt.ylabel("Category")
plt.tight_layout()
plt.show()

customer_total.head(5).plot(kind='bar', figsize=(6,4))
plt.title("Top 5 Customers by Transaction Amount")
plt.xlabel("Customer ID")
plt.ylabel("Total Amount")
plt.tight_layout()
plt.show()
