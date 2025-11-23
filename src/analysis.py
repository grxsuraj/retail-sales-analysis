import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Connect to your database
con = sqlite3.connect("C:/Users/suraj/OneDrive/Documents/Desktop/retail-sales-analysis/database/retail.db")

# Read the table
df = pd.read_sql("SELECT * FROM sales", con, parse_dates=['Date'])

con.close()

print("Data Loaded Successfully!")
print(df.head())

# -----------------------------
# 1️⃣ TOTAL REVENUE
# -----------------------------
total_revenue = df['Total'].sum()
print("\nTotal Revenue:", total_revenue)

# -----------------------------
# 2️⃣ REVENUE BY CATEGORY
# -----------------------------
category_rev = df.groupby("Category")['Total'].sum()

print("\nRevenue by Category:")
print(category_rev)

# Plot
category_rev.plot(kind='bar')
plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Total Revenue")
plt.tight_layout()
plt.show()

# -----------------------------
# 3️⃣ TOP 10 PRODUCTS BY REVENUE
# -----------------------------
product_rev = df.groupby("Product")['Total'].sum().sort_values(ascending=False).head(10)

print("\nTop 10 Products by Revenue:")
print(product_rev)

# Plot
product_rev.plot(kind='bar')
plt.title("Top 10 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

# -----------------------------
# 4️⃣ MONTHLY SALES TREND
# -----------------------------
df['Month'] = df['Date'].dt.to_period('M').astype(str)

monthly_sales = df.groupby("Month")['Total'].sum()

print("\nMonthly Sales Trend:")
print(monthly_sales)

plt.plot(monthly_sales.index, monthly_sales.values, marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
