import pandas as pd
import sqlite3

# Load the cleaned Excel file
df = pd.read_excel("C:/Users/suraj/OneDrive/Documents/Desktop/retail-sales-analysis/data/sales_cleaned.xlsx")

# Connect to database (creates file if not exists)
con = sqlite3.connect("C:/Users/suraj/OneDrive/Documents/Desktop/retail-sales-analysis/database/retail.db")

# Save dataframe into SQL table
df.to_sql("sales", con, if_exists="replace", index=False)

con.close()

print("Database created successfully! Table name: sales")
