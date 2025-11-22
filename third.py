# Simple Sales Data Analysis Program
sales_data = {
    "Laptop": 150000,
    "Mobile": 220000,
    "Headphones": 80000,
    "Tablet": 120000,
    "Smart Watch": 95000
}

# Calculate Total Sales
total_sales = sum(sales_data.values())

# Find Best-Selling Product
best_product = max(sales_data, key=sales_data.get)
best_sales = sales_data[best_product]

# Create Basic Sales Report
print("Simple Sales Report")
for product, amount in sales_data.items():
    print(f"{product}: ₹{amount}")
print("----------------------------")
print(f"Total Sales: ₹{total_sales}")
print(f"Best-Selling Product: {best_product} (₹{best_sales})")
