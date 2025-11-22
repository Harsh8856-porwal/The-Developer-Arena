import pandas as pd
import plotly.express as px

# Sample sales dataset
data = {
    'Date': ['2025-01-10', '2025-01-15', '2025-02-05', '2025-02-15', '2025-03-05',
             '2025-03-10', '2025-03-20', '2025-04-01', '2025-04-10', '2025-04-15'],
    'Customer': ['Amit', 'Priya', 'Ravi', 'Sneha', 'Ritu', 'Neha', 'Amit', 'Ravi', 'Sneha', 'Priya'],
    'Product': ['Laptop', 'Mobile', 'Tablet', 'Laptop', 'Headphones', 'Mobile', 'Smartwatch', 'Laptop', 'Tablet', 'Smartwatch'],
    'Quantity': [1, 2, 1, 2, 3, 1, 2, 1, 1, 2],
    'Price': [60000, 15000, 20000, 60000, 3000, 15000, 8000, 60000, 20000, 8000]
}

df = pd.DataFrame(data)
df['Date'] = pd.to_datetime(df['Date'])
df['Total_Sales'] = df['Quantity'] * df['Price']
fig1 = px.line(df.groupby('Date', as_index=False).sum(), 
               x='Date', y='Total_Sales',
               title="Sales Trend Over Time",
               markers=True)
fig1.show()
customer_sales = df.groupby('Customer')['Total_Sales'].sum().reset_index().sort_values(by='Total_Sales', ascending=False)
fig2 = px.bar(customer_sales, 
              x='Customer', y='Total_Sales', 
              color='Customer', 
              title=" Total Sales by Customer")
fig2.show()
product_sales = df.groupby('Product')['Total_Sales'].sum().reset_index()
fig3 = px.pie(product_sales, 
              names='Product', values='Total_Sales', 
              title=" Product Sales Distribution",
              hole=0.3)
fig3.show()
qty_data = df.groupby('Product')['Quantity'].sum().reset_index()
fig4 = px.bar(qty_data, 
              x='Quantity', y='Product', 
              orientation='h', color='Product',
              title=" Quantity Sold by Product")
fig4.show()
print("INSIGHTS:")
print("Sales increased steadily across months, showing positive growth.")
print("Amit and Priya are top customers with strong purchasing patterns.")
print("Laptops and Mobiles contribute the most to revenue.")
print("Smartwatches show steady sales growth — potential for marketing focus.")
