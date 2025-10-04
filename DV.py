# Step 1: Import the tools we need
# pandas is for handling data (like in a spreadsheet)
# matplotlib.pyplot is for creating charts and graphs
import pandas as pd
import matplotlib.pyplot as plt

# --- Step 2: Create our own simple data ---
# We don't need a file. We can create the data right here!
# This is a list of dictionaries, where each dictionary is like a row in a spreadsheet.
sales_data = [
    {'Date': '2023-01-15', 'Product': 'Laptop', 'Category': 'Electronics', 'Sales': 1200},
    {'Date': '2023-01-20', 'Product': 'Mouse', 'Category': 'Electronics', 'Sales': 25},
    {'Date': '2023-02-10', 'Product': 'Book', 'Category': 'Education', 'Sales': 20},
    {'Date': '2023-02-15', 'Product': 'Laptop', 'Category': 'Electronics', 'Sales': 1500},
    {'Date': '2023-03-05', 'Product': 'T-Shirt', 'Category': 'Clothing', 'Sales': 30},
    {'Date': '2023-03-12', 'Product': 'Book', 'Category': 'Education', 'Sales': 20},
    {'Date': '2023-04-20', 'Product': 'Mouse', 'Category': 'Electronics', 'Sales': 25},
    {'Date': '2023-04-25', 'Product': 'Jeans', 'Category': 'Clothing', 'Sales': 60},
    {'Date': '2023-05-10', 'Product': 'Laptop', 'Category': 'Electronics', 'Sales': 1100},
    {'Date': '2023-05-18', 'Product': 'T-Shirt', 'Category': 'Clothing', 'Sales': 30},
]

# Turn our list of data into a pandas DataFrame. A DataFrame is like a table.
df = pd.DataFrame(sales_data)

# --- Step 3: Create Visualizations ---

# --- Chart 1: Bar Chart - Total Sales by Category ---
# First, let's group our data by 'Category' and sum up the 'Sales' for each one.
category_sales = df.groupby('Category')['Sales'].sum()

# Now, create the bar chart
plt.figure(figsize=(8, 5)) # Set the size of the chart
category_sales.plot(kind='bar', color=['#1f77b4', '#ff7f0e', '#2ca02c']) # Choose colors
plt.title('Total Sales per Category') # Add a title
plt.xlabel('Product Category') # Label for the x-axis
plt.ylabel('Total Sales ($)')   # Label for the y-axis
plt.xticks(rotation=0) # Keep the category names horizontal
plt.tight_layout() # Make sure everything fits nicely
plt.show() # Display the chart


# --- Chart 2: Pie Chart - Sales Share by Product ---
# Group by 'Product' and sum the 'Sales'
product_sales = df.groupby('Product')['Sales'].sum()

# Create the pie chart
plt.figure(figsize=(8, 8))
product_sales.plot(kind='pie', autopct='%1.1f%%', startangle=90) # autopct shows percentages
plt.title('Sales Share by Product')
plt.ylabel('') # Hide the y-label as it's not needed for a pie chart
plt.tight_layout()
plt.show()


# --- Chart 3: Line Chart - Sales Over Time ---
# For a line chart, we need to make sure the 'Date' column is treated as a real date.
df['Date'] = pd.to_datetime(df['Date'])

# We need to sort the data by date to draw the line correctly
df_sorted = df.sort_values('Date')

# Create the line chart
plt.figure(figsize=(10, 5))
plt.plot(df_sorted['Date'], df_sorted['Sales'], marker='o', linestyle='-')
plt.title('Sales Over Time')
plt.xlabel('Date')
plt.ylabel('Sales per Transaction ($)')
plt.grid(True) # Add a grid for easier reading
plt.tight_layout()
plt.show()
