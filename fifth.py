import pandas as pd
import matplotlib.pyplot as plt
# Sample dataset: Customer, Product, Quantity, Price per unit
data = {
    'Customer': ['Amit', 'Priya', 'Ravi', 'Sneha', 'Amit', 'Ritu', 'Priya', 'Ravi', 'Sneha', 'Amit'],
    'Product': ['Laptop', 'Mobile', 'Tablet', 'Headphones', 'Mobile', 'Laptop', 'Smartwatch', 'Mobile', 'Tablet', 'Headphones'],
    'Quantity': [1, 2, 1, 3, 1, 1, 2, 1, 2, 1],
    'Price': [60000, 15000, 20000, 3000, 15000, 60000, 5000, 15000, 20000, 3000]
}

df = pd.DataFrame(data)

# Calculate total sales per transaction
df['Total_Sales'] = df['Quantity'] * df['Price']
print(df)
# Total sales per customer
customer_sales = df.groupby('Customer')['Total_Sales'].sum().sort_values(ascending=False)

# Total sales per product
product_sales = df.groupby('Product')['Total_Sales'].sum().sort_values(ascending=False)

# Identify top customer
top_customer = customer_sales.idxmax()
top_sales = customer_sales.max()

print("\nTotal Sales per Customer:\n", customer_sales)
print("\nTotal Sales per Product:\n", product_sales)
print(f"\nTop Customer: {top_customer} (Total Purchase: ₹{top_sales})")
plt.figure(figsize=(7,4))
customer_sales.plot(kind='bar', color='skyblue')
plt.title("Sales by Customer")
plt.ylabel("Total Sales (₹)")
plt.xlabel("Customer")
plt.show()
plt.figure(figsize=(6,6))
plt.pie(product_sales, labels=product_sales.index, autopct='%1.1f%%', startangle=140)
plt.title("Sales Distribution by Product")
plt.show()
print("\n INSIGHTS:")
print("Amit is the top customer with the highest total purchase amount.")
print("Laptops and Mobiles contribute the most to overall sales.")
print("High product diversity indicates a mix of tech products are popular.")
print("Priya and Sneha are consistent buyers, showing strong customer loyalty.")
