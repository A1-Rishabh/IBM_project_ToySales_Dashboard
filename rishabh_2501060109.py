
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
diwali = pd.read_csv("Expanded_Toy_Sales_Dataset_500.csv")

print(diwali.head())

# Display dataset information
diwali.info()

# Statistical summary
print(diwali.describe())

print(diwali.tail())

# Remove missing values
print(diwali.dropna())

# Fill missing values with "demo"
d = diwali.fillna("demo")
d.info()

# 1. Toy Sales by Region
x = diwali.groupby('Region')['Total_Revenue_INR'].sum().sort_values(ascending=False)

plt.figure(figsize=(8,5))
plt.bar(x.index, x.values, color='orange', edgecolor='black')

plt.xlabel("Region")
plt.ylabel("Total Revenue (INR)")
plt.title("Toy Sales by Region")
plt.show()

# 2. Customer Age Distribution
x = diwali['Customer_Age'].dropna()

plt.figure(figsize=(8,5))
plt.hist(x, bins=10, edgecolor='black', color='lightgreen')

plt.xlabel("Customer Age")
plt.ylabel("Number of Customers")
plt.title("Customer Age Distribution")
plt.show()

# 3. Payment Method Distribution
x = diwali['Payment_Method'].value_counts()

plt.figure(figsize=(8,7))
plt.pie(x.values, labels=x.index, autopct='%1.1f%%',
        startangle=90)

plt.title("Payment Method Distribution")
plt.show()

# 4. Profit by Toy Category
x = diwali.groupby('Toy_Category')['Estimated_Profit_INR'].sum().sort_values()

plt.figure(figsize=(9,6))
plt.barh(x.index, x.values, color='teal', edgecolor='black')

plt.xlabel("Estimated Profit (INR)")
plt.ylabel("Toy Category")
plt.title("Profit by Toy Category")
plt.tight_layout()
plt.show()

# 5. Discount Percentage Distribution
x = diwali['Discount_Percent'].dropna()

plt.figure(figsize=(8,5))
plt.hist(x, bins=10, color='gold',
         edgecolor='black')

plt.xlabel("Discount Percentage")
plt.ylabel("Number of Orders")
plt.title("Discount Percentage Distribution")
plt.show()
