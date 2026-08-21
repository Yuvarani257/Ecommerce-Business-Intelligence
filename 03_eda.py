import pandas as pd
import numpy as np

print("EXPLORATORY DATA ANALYSIS STARTED")
# STEP 1: LOAD DATASET
df = pd.read_csv("Data/ecommerce_orders_cleaned.csv")

# Convert Order_Date to datetime
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
print("\n Dataset Loaded Successfully!")
print("Shape:", df.shape)

# STEP 2: CREATE DATE FEATURES
# Create Year-Month column for monthly analysis
df["Year_Month"] = df["Order_Date"].dt.to_period("M").astype(str)
df["Month_Name"] = df["Order_Date"].dt.month_name() # Create Month Name
df["Order_Year"] = df["Order_Date"].dt.year # Create Order Year
df["Order_Quarter"] = df["Order_Date"].dt.quarter # Create Order Quarter
print("\n Date Features Created Successfully!")

# STEP 3: BASIC EDA SUMMARY
print("BASIC EDA SUMMARY")

# Dataset Shape
print("\n Dataset Shape:")
print(df.shape)

# Column Names
print("\n Column Names:")
print(df.columns.tolist())

# Data Types
print("\n Data Types:")
print(df.dtypes)

# Statistical Summary
print("\n Statistical Summary:")
print(df.describe())

# Categorical Columns Summary
print("\n Categorical Columns Summary:")

# Use include="str" because your pandas version uses string dtype
print(df.describe(include="str"))

# STEP 4: SALES PERFORMANCE ANALYSIS
print("SALES PERFORMANCE ANALYSIS")
total_revenue = df["Order_Amount"].sum() # Total Revenue
total_profit = df["Profit_Amount"].sum() # Total Profit 
total_orders = df["Order_ID"].nunique() # Total Orders 
total_customers = df["Customer_ID"].nunique() # Total Customers
average_order_value = df["Order_Amount"].mean() # Average Order Value 
average_profit = df["Profit_Amount"].mean() # Average Profit Per Order

print("\n Total Revenue:", round(total_revenue, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Average Order Value:", round(average_order_value, 2))
print("Average Profit Per Order:", round(average_profit, 2))

# STEP 5: MONTHLY SALES ANALYSIS
print("MONTHLY SALES ANALYSIS")
monthly_sales = (
    df.groupby("Year_Month")
      .agg(
          Revenue=("Order_Amount", "sum"),
          Profit=("Profit_Amount", "sum"),
          Orders=("Order_ID", "nunique")
      )
      .reset_index()
)
print("\n Monthly Sales Analysis:")
print(monthly_sales.head(12))

# STEP 6: PRODUCT CATEGORY ANALYSIS
print("PRODUCT CATEGORY ANALYSIS")
category_analysis = (
    df.groupby("Product_Category")
      .agg(
          Revenue=("Order_Amount", "sum"),
          Profit=("Profit_Amount", "sum"),
          Orders=("Order_ID", "nunique"),
          Quantity=("Quantity", "sum")
      )
      .sort_values("Revenue", ascending=False)
)
print("\n Product Category Analysis:")
print(category_analysis)

# STEP 7: CUSTOMER SEGMENT ANALYSIS
print("CUSTOMER SEGMENT ANALYSIS")
customer_segment_analysis = (
    df.groupby("Customer_Segment")
      .agg(
          Revenue=("Order_Amount", "sum"),
          Profit=("Profit_Amount", "sum"),
          Orders=("Order_ID", "nunique"),
          Customers=("Customer_ID", "nunique"),
          Average_Order_Value=("Order_Amount", "mean")
      )
      .sort_values("Revenue", ascending=False)
)
print("\n Customer Segment Analysis:")
print(customer_segment_analysis)

# STEP 8: SAVE EDA RESULTS
monthly_sales.to_csv(
    "Data/monthly_sales_analysis.csv",
    index=False
)
category_analysis.to_csv(
    "Data/category_analysis.csv"
)
customer_segment_analysis.to_csv(
    "Data/customer_segment_analysis.csv"
)
print("EDA ANALYSIS PART 1 COMPLETED SUCCESSFULLY!")

# Step 9 : Yearly Sales Analysis
print("YEARLY SALES ANALYSIS")
yearly_sales = (
    df.groupby("Order_Year")
      .agg(
          Revenue=("Order_Amount","sum"),
          Profit=("Profit_Amount","sum"),
          Orders=("Order_ID","nunique"),
          Customers=("Customer_ID","nunique")
      )
      .reset_index()
)
print(yearly_sales)

# Step 10 : Quarterly Sales Analysis
print("QUARTERLY SALES ANALYSIS")
quarter_sales = (
    df.groupby("Order_Quarter")
      .agg(
          Revenue=("Order_Amount","sum"),
          Profit=("Profit_Amount","sum"),
          Orders=("Order_ID","nunique")
      )
      .reset_index()
)
print(quarter_sales)

# Step 11 : Brand Performance
print("TOP BRANDS")
brand_analysis = (
    df.groupby("Brand")
      .agg(
          Revenue=("Order_Amount","sum"),
          Profit=("Profit_Amount","sum"),
          Orders=("Order_ID","nunique")
      )
      .sort_values("Revenue",ascending=False)
)
print(brand_analysis.head(10))

# Step 12 : Top Products
print("TOP PRODUCTS")
product_analysis = (
    df.groupby("Product_ID")
      .agg(
          Revenue=("Order_Amount","sum"),
          Quantity=("Quantity","sum"),
          Orders=("Order_ID","nunique")
      )
      .sort_values("Revenue",ascending=False)
)
print(product_analysis.head(10))

# Step 13 : Country Analysis
print("COUNTRY ANALYSIS")
country_analysis = (
    df.groupby("Country")
      .agg(
          Revenue=("Order_Amount","sum"),
          Profit=("Profit_Amount","sum"),
          Customers=("Customer_ID","nunique")
      )
      .sort_values("Revenue",ascending=False)
)
print(country_analysis)

# Step 14 : City Analysis
print("CITY ANALYSIS")
city_analysis = (
    df.groupby("City")
      .agg(
          Revenue=("Order_Amount","sum"),
          Profit=("Profit_Amount","sum"),
          Orders=("Order_ID","nunique")
      )
      .sort_values("Revenue",ascending=False)
)
print(city_analysis.head(10))

# PAYMENT METHOD ANALYSIS
print("\n PAYMENT METHOD ANALYSIS")
payment_analysis = (
    df.groupby("Payment_Method")
      .agg(
          Revenue=("Order_Amount","sum"),
          Orders=("Order_ID","nunique"),
          Profit=("Profit_Amount","sum")
      )
      .sort_values("Revenue",ascending=False)
)
print(payment_analysis)

# DEVICE TYPE ANALYSIS
print("\n DEVICE TYPE ANALYSIS")
device_analysis = (
    df.groupby("Device_Type")
      .agg(
          Revenue=("Order_Amount","sum"),
          Orders=("Order_ID","nunique"),
          Customers=("Customer_ID","nunique")
      )
      .sort_values("Revenue",ascending=False)
)
print(device_analysis)

# TRAFFIC SOURCE ANALYSIS
print("\n TRAFFIC SOURCE ANALYSIS")
traffic_analysis = (
    df.groupby("Traffic_Source")
      .agg(
          Revenue=("Order_Amount","sum"),
          Orders=("Order_ID","nunique")
      )
      .sort_values("Revenue",ascending=False)
)
print(traffic_analysis)

# SHIPPING METHOD ANALYSIS
print("\n SHIPPING METHOD ANALYSIS")
shipping_analysis = (
    df.groupby("Shipping_Method")
      .agg(
          Revenue=("Order_Amount","sum"),
          Orders=("Order_ID","nunique"),
          Average_Delivery=("Delivery_Days","mean")
      )
      .sort_values("Revenue",ascending=False)
)
print(shipping_analysis)

# RETURN ANALYSIS
print("\n RETURN ANALYSIS")
return_analysis = (
    df.groupby("Returned")
      .agg(
          Orders=("Order_ID","nunique"),
          Revenue=("Order_Amount","sum"),
          Profit=("Profit_Amount","sum")
      )
)
print(return_analysis)

# REVIEW RATING ANALYSIS
print("\n REVIEW RATING ANALYSIS")
rating_analysis = (
    df.groupby("Review_Rating")
      .agg(
          Revenue=("Order_Amount","sum"),
          Orders=("Order_ID","nunique")
      )
      .sort_index()
)
print(rating_analysis)

# MEMBERSHIP ANALYSIS
print("\n MEMBERSHIP ANALYSIS")
membership_analysis = (
    df.groupby("Membership_Status")
      .agg(
          Revenue=("Order_Amount","sum"),
          Customers=("Customer_ID","nunique"),
          Orders=("Order_ID","nunique")
      )
      .sort_values("Revenue",ascending=False)
)
print(membership_analysis)

# HIGH VALUE ORDER ANALYSIS
print("\n HIGH VALUE ORDER ANALYSIS")
high_value_analysis = (
    df.groupby("High_Value_Order")
      .agg(
          Orders=("Order_ID","nunique"),
          Revenue=("Order_Amount","sum"),
          Profit=("Profit_Amount","sum")
      )
)
print(high_value_analysis)

# HOLIDAY SEASON ANALYSIS
print("\n HOLIDAY SEASON ANALYSIS")
holiday_analysis = (
    df.groupby("Holiday_Season")
      .agg(
          Revenue=("Order_Amount","sum"),
          Orders=("Order_ID","nunique")
      )
)
print(holiday_analysis)

# SEASON ANALYSIS
print("\n SEASON ANALYSIS")
season_analysis = (
    df.groupby("Season")
      .agg(
          Revenue=("Order_Amount","sum"),
          Orders=("Order_ID","nunique"),
          Profit=("Profit_Amount","sum")
      )
      .sort_values("Revenue",ascending=False)
)
print(season_analysis)

# TOP CUSTOMERS
print("\n TOP 10 CUSTOMERS")
top_customers = (
    df.groupby("Customer_ID")
      .agg(
          Revenue=("Order_Amount","sum"),
          Orders=("Order_ID","nunique"),
          Profit=("Profit_Amount","sum")
      )
      .sort_values("Revenue",ascending=False)
      .head(10)
)
print(top_customers)

# WAREHOUSE ANALYSIS
print("\n WAREHOUSE ANALYSIS")
warehouse_analysis = (
    df.groupby("Warehouse_Region")
      .agg(
          Revenue=("Order_Amount","sum"),
          Orders=("Order_ID","nunique")
      )
      .sort_values("Revenue",ascending=False)
)
print(warehouse_analysis)
print("EDA COMPLETED SUCCESSFULLY")

