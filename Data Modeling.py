import pandas as pd


# DATA MODELING

# Load the cleaned dataset
df = pd.read_csv('intial_dataset_cleaned.csv', encoding='utf-8')

# Extract Customers table
customers_df = df[['Customer_ID', 'First_Name', 'Last_Name', 'Email', 'Gender', 'Age']].drop_duplicates()
customers_df.to_csv('customers.csv', index=False, encoding='utf-8')

# Extract Locations table
locations_df = df[['Postal_Code', 'State']].drop_duplicates()
locations_df.to_csv('locations.csv', index=False, encoding='utf-8')

# Extract Products table
products_df = df[['Product_ID', 'Product_Name', 'Category', 'Sub_Category', 'Price_Sold', 'Cost', 'Gross_Profit']].drop_duplicates()
products_df.to_csv('products.csv', index=False, encoding='utf-8')

# Extract Orders table with updated Total Price and Total Gross Profit
orders_df = df[['Order_ID', 'Customer_ID', 'Product_ID', 'Postal_Code', 'Quantity', 'Order_Date', 'Sales_Channel']]

# Recalculate Total Price and Total Gross Profit
orders_df = orders_df.merge(products_df[['Product_ID', 'Price_Sold', 'Gross_Profit']], on='Product_ID', how='left')
orders_df['Total_Price'] = orders_df['Quantity'] * orders_df['Price_Sold']
orders_df['Total_Gross_Profit'] = orders_df['Quantity'] * orders_df['Gross_Profit']

# Drop unnecessary columns before saving
orders_df = orders_df[['Order_ID', 'Customer_ID', 'Product_ID', 'Postal_Code', 'Quantity', 'Order_Date', 'Sales_Channel', 'Total_Price', 'Total_Gross_Profit']]
orders_df.to_csv('orders.csv', index=False, encoding='utf-8')

print("Data modeling done successfully")
