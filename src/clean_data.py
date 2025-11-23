import pandas as pd
import numpy as np

# 1. Load the raw Excel file
df = pd.read_excel("../data/sales_raw.xlsx")

# 2. Remove duplicate rows
df = df.drop_duplicates()

# 3. Fix the Date column
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Remove rows where Date is BAD or empty
df = df.dropna(subset=['Date'])

# 4. Fill missing Product/Category names
df['Product'] = df['Product'].fillna("Unknown")
df['Category'] = df['Category'].fillna("Unknown")

# 5. Fix Quantity (replace negative with positive)
df['Quantity'] = df['Quantity'].astype(int)
df.loc[df['Quantity'] < 0, 'Quantity'] = df['Quantity'].abs()

# 6. Fix missing Prices using median price
df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
df['Price'] = df['Price'].fillna(df['Price'].median())

# 7. Create Total Amount column
df['Total'] = df['Price'] * df['Quantity']

# 8. Save the cleaned file
df.to_excel("../data/sales_cleaned.xlsx", index=False)

df.to_excel("C:/Users/suraj/OneDrive/Documents/Desktop/retail-sales-analysis/data/sales_cleaned.xlsx", index=False)
print("Cleaning completed and file saved!")

