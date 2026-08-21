import pandas as pd 
import numpy as np 

print("FEATURE ENGINEERING STARTED")

# Load Cleaned dataset 
df = pd.read_csv("Data/ecommerce_orders_cleaned.csv")

# Convert Order Date
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
print("\n Dataset Loaded Successfully!")
print(df.shape)

# Step 1 : Creating business feature 
print("\n Creating Business Features")
# Revenue per Unit
df["Revenue_Per_Unit"] = df["Order_Amount"] / df["Quantity"]
# Profit Percentage
df["Profit_Percentage"] = (df["Profit_Amount"] / df["Order_Amount"]) * 100
print("Revenue and Profit Features Created!")

# Step 2 : Creating Customer feature
print("\n Creating Customer Feature")
# Age Group 
df["Age_Group"] = pd.cut(df["Customer_Age"],bins=[0,25,35,45,60,100],labels=["18-25","26-35","36-45","46-60","60+"]) #These are the boundaries
# High Customer Lifetime Value
average_clv = df["Customer_Lifetime_Value"].mean()

df["High_CLV"] = np.where(df["Customer_Lifetime_Value"] >= average_clv,"Yes","No")
print("Customer Features Created!")

# Step 3 : Creating Product features
print("\n Creating Product Features")
# Quantity Bucket
df["Quantity_Bucket"] = pd.cut(df["Quantity"],bins=[0, 2, 5, 10, 100],labels=["Low", "Medium", "High", "Bulk"])
# Discount Bucket
df["Discount_Bucket"] = pd.cut(df["Discount_Percent"],bins=[0, 10, 20, 30, 100],labels=["Low Discount", "Medium Discount", "High Discount", "Very High Discount"])
# High Discount Flag
df["High_Discount"] = np.where(df["Discount_Percent"] >= 20,"Yes","No")
print("Product Features Created!")

# Step 4 : Creating Shipping feature 
print("\n Creating Shipping Features")
# Delivery Speed Category
df["Delivery_Speed"] = pd.cut(df["Delivery_Days"],bins=[0, 2, 5, 10, 30],labels=["Fast", "Standard", "Slow", "Very Slow"])
# Fast Delivery Flag
df["Fast_Delivery"] = np.where(df["Delivery_Days"] <= 2,"Yes","No")
print("Shipping Features Created!")

# Step 5 : Creating Rating Fearure 
print("\n Creating Rating Features")
# Rating Category
df["Rating_Category"] = pd.cut(df["Review_Rating"],bins=[0, 2, 3, 4, 5],labels=["Poor", "Average", "Good", "Excellent"])
print("Rating Features Created!")

# Final Result 
print("\n Saving Featured Dataset") # Save the dataset
df.to_csv("Data/ecommerce_orders_featured.csv", index=False)
print("Featured Dataset Saved Successfully!")
print("\n Final Dataset Shape:")
print(df.shape)
print("\n New Columns Added:")
new_columns = [
    "Revenue_Per_Unit",
    "Profit_Percentage",
    "Age_Group",
    "High_CLV",
    "Quantity_Bucket",
    "Discount_Bucket",
    "High_Discount",
    "Delivery_Speed",
    "Fast_Delivery",
    "Rating_Category"
]
for col in new_columns:
    print("Correct", col)
print("\n FEATURE ENGINEERING COMPLETED SUCCESSFULLY!")