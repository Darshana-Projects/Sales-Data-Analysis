import pandas as pd

# sample data create
data = {
    "product": ["A", "B", "A", "C", "B", "A"],
    "Sales": [100, 200, 150, 300, 250, 200],
    "Month": ["Jan", "Jan", "Feb", "Feb", "Mar", "Mar"]
}

df = pd.DataFrame(data)

# data display
print("Full Data:")
print(df)

# Total sales
total_sales = df["Sales"].sum()
print("\nTotal sales:", total_sales)

# product-wise sales
product_sales = df.groupby("product")["Sales"].sum()
print("\nSales by product:")
print(product_sales)

# month-wise sales
month_sales = df.groupby("Month")["Sales"].sum()
print("\nSales by month:")
print(month_sales)

# top selling product
top_product = product_sales.idxmax()
print("\nTop selling product:", top_product)
