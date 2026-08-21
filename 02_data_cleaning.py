import pandas as pd
import os

# Load Dataset
df = pd.read_csv("Data/ecommerce_orders_dataset.csv")
print("DATA CLEANING AND VALIDATION STARTED")

# Display Dataset Shape
print("\n Original Shape:")
print(df.shape)

# Create a Copy 
cleaned_df = df.copy()

# Convert Date Column
cleaned_df["Order_Date"] = pd.to_datetime(cleaned_df["Order_Date"],errors="coerce")
print("\n Order Date converted to datetime.")

# Check Invalid Dates
invalid_dates = cleaned_df["Order_Date"].isna().sum()
print("\nInvalid Dates:")
print(invalid_dates)

# Check Missing Values 
missing_values = cleaned_df.isnull().sum()
print("\n Missing Values:")
print(missing_values[missing_values > 0])

# Remove Duplicates Rows 
duplicate_rows = cleaned_df.duplicated().sum()
print("\n Duplicate Rows Before Cleaning:")
print(duplicate_rows)
cleaned_df = cleaned_df.drop_duplicates()
print("\n Duplicates Rows After Cleaning:")
print(cleaned_df.duplicated().sum())

# Check Duplicate Order IDs
duplicate_order_ids = cleaned_df["Order_Date"].duplicated().sum()
print("\n Duplicate Order IDs:")
print(duplicate_order_ids)

# Check numerical columns for negative values
numeric_columns = cleaned_df.select_dtypes(include=["int64","float64"]).columns
print("\n Negative Values Check:")
for column in numeric_columns:
    negative_count = (cleaned_df[column] < 0).sum()
    if negative_count > 0:
        print(f"{column}:{negative_count}negative values")

# Check Business Logic
print("\n Business Logic Validation:")
# Quantity should be greater than zero
invalid_quantity = (cleaned_df["Quantity"] <= 0).sum()
print("Invalid Quantity:", invalid_quantity)
# Unit Price should not be negative
invalid_unit_price = (cleaned_df["Unit_Price"] < 0).sum()
print("Invalid Unit Price:", invalid_unit_price)
# Order Amount should not be negative
invalid_order_amount = (cleaned_df["Order_Amount"] < 0).sum()
print("Invalid Order Amount:", invalid_order_amount)
# Delivery days should not be negative
invalid_delivery_days = (cleaned_df["Delivery_Days"] < 0).sum()
print("Invalid Delivery Days:", invalid_delivery_days)
# Discount percentage should be between 0 and 100
invalid_discount = (
    (cleaned_df["Discount_Percent"] < 0) |
    (cleaned_df["Discount_Percent"] > 100)
).sum()
print("Invalid Discount Percentage:", invalid_discount)
# Review rating should be between 1 and 5
invalid_rating = (
    (cleaned_df["Review_Rating"] < 1) |
    (cleaned_df["Review_Rating"] > 5)
).sum()
print("Invalid Review Rating:", invalid_rating)

# CREATE ADDITIONAL BUSINESS COLUMNS
# Year-Month for monthly analysis
cleaned_df["Year_Month"] = cleaned_df["Order_Date"].dt.to_period("M").astype(str)
# Order Month Name
cleaned_df["Month_Name"] = cleaned_df["Order_Date"].dt.month_name()
# Order Year
cleaned_df["Order_Year"] = cleaned_df["Order_Date"].dt.year
# Order Quarter
cleaned_df["Order_Quarter"] = (
    "Q" + cleaned_df["Order_Date"].dt.quarter.astype(str)
)
# Profit per Order
cleaned_df["Profit_Per_Order"] = cleaned_df["Profit_Amount"]
# Revenue per Unit
cleaned_df["Revenue_Per_Unit"] = (
    cleaned_df["Order_Amount"] /
    cleaned_df["Quantity"].replace(0, pd.NA)
)

# CHECK FINAL DATASET
print("\nFinal Shape:")
print(cleaned_df.shape)
print("\nFinal Columns:")
print(cleaned_df.columns.tolist())
print("DATA CLEANING COMPLETED SUCCESSFULLY!")


print("\n" + "=" * 70)
print("ORDER ID INVESTIGATION")
print("=" * 70)

print("\nTotal Rows:")
print(len(cleaned_df))

print("\nUnique Order IDs:")
print(cleaned_df["Order_ID"].nunique())

print("\nDuplicate Order ID Count:")
print(cleaned_df["Order_ID"].duplicated().sum())

print("\nNumber of Orders with Multiple Records:")
order_id_counts = cleaned_df["Order_ID"].value_counts()

print((order_id_counts > 1).sum())

print("\nTop Repeated Order IDs:")
print(order_id_counts.head(10))

print("\nSample Repeated Order ID Records:")

repeated_ids = order_id_counts[
    order_id_counts > 1
].index[:3]

print(
    cleaned_df[
        cleaned_df["Order_ID"].isin(repeated_ids)
    ][
        [
            "Order_ID",
            "Customer_ID",
            "Order_Date",
            "Product_ID",
            "Product_Category",
            "Quantity",
            "Order_Amount",
            "Profit_Amount"
        ]
    ]
)

df.to_csv("Data/ecommerce_orders_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")


