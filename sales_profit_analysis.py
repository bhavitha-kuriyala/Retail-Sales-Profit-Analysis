import pandas as pd

# Load retail dataset
df = pd.read_csv('retail_sales_data.csv')

# 1. Overall Sales, Profit & Profit Margin
total_sales = df['sales'].sum()
total_profit = df['profit'].sum()
profit_margin = (total_profit / total_sales) * 100

print(f"Total Sales: ₹{total_sales:,.2f}")
print(f"Total Profit: ₹{total_profit:,.2f}")
print(f"Overall Profit Margin: {profit_margin:.2f}%\n")

# 2. Region-wise Sales & Profit
region_summary = df.groupby('region')[['sales', 'profit']].sum().sort_values(by='sales', ascending=False)
print("--- Region-wise Performance ---")
print(region_summary, "\n")

# 3. Category-wise Profitability
category_summary = df.groupby('category')[['sales', 'profit']].sum()
print("--- Category-wise Performance ---")
print(category_summary, "\n")

# 4. Loss-Making Orders (Impact of High Discounts)
loss_orders = df[df['profit'] < 0][['sale_id', 'city', 'sub_category', 'sales', 'discount', 'profit']]
print("--- Loss-Making Transactions ---")
print(loss_orders)
