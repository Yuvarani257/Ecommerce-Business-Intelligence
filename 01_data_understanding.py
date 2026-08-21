import pandas as pd #pandas are used to read and analyze datasets
import os #it is the operating system 

# Defined dataset path 
file_path = ("Data/ecommerce_orders_dataset.csv")

# Checks the file
# if not os.path.exists(file_path):
#     print("ERROR: Dataset file not found!")
#     print("Please check the file path:", file_path)
# else:
#     print("Dataset file found successfully!")

# Load Dataset 
df = pd.read_csv(file_path)
print("DATASET LOADED SUCCESSFULLY")

# Display Dataset Shape
print("\n Dataset Shape:")
print(df.shape)

# Display Dataset Column Names 
print("\n Column Names:")
print(df.columns.tolist())

# Display Dataset First 5 Rows
print("\n First 5 Rows:")
print(df.head())

# Display Dataset Data Types
print("\n Dataset Datatypes:")
print(df.dtypes)

# Check Missing Values
print("\n Missing Values:")
print(df.isnull().sum())

# Check Duplicate Rows 
print("\n Duplicate Rows:")
print(df.duplicated().sum())

# Check Duplicate Order IDs
print("\n Duplicate Order IDs:")
print(df["Order_ID"].duplicated().sum())

# Check Unique Customers
print("\n Unique Customers:")
print(df["Customer_ID"].nunique())

# Check Unique Products
print("\n Unique Products:")
print(df["Product_ID"].nunique())

# Convert Order_Date to Datatime
df["Order_Date"] = pd.to_datetime(df["Order_Date"],errors="coerce")
print("\n Order Range Date")
print("Start Date:",df["Order_Date"].min())
print("End Date:",df["Order_Date"].max())

# Check Invalid Dates
print("\n Invalid Dates:")
print(df["Order_Date"].isnull().sum())

# Basic Numerical Statistics
print("\n Basic Numerical Statistics:")
print(df.describe())

# Check Negative Values
numeric_columns = df.select_dtypes(
        include=["int64", "float64"]
    ).columns
print("\nNegative Values:")
    
for column in numeric_columns:
    negative_count = (df[column] < 0).sum()

    if negative_count > 0:
        print(
            f"{column}: "
            f"{negative_count} negative values"
        )

# Check important categorical columns
categorical_columns = [
        "Customer_Gender",
        "Country",
        "Customer_Segment",
        "Product_Category",
        "Payment_Method",
        "Device_Type",
        "Traffic_Source",
        "Membership_Status",
        "Shipping_Method",
        "Order_Status",
        "Returned"
    ]
print("\n Unique Values important Categorical Columns:")
for columns in categorical_columns:
    if columns in df.columns:
        print("\n" + column)
        print(df[column].value_counts().head(10))

# Final Result 
print("DATASET UNDERSTANDING COMPLETED SUCCESSFULLY!")

