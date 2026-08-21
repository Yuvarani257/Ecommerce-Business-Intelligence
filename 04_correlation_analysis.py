import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns 

print("CORRELATION ANALYIS STARTED")

# # Load Dataset
df = pd.read_csv("Data/ecommerce_orders_cleaned.csv")
print("\n Dataset Loaded Successfully!")
print(df.shape)

# # Data Conversion
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Select Numeric Columns 
numerical_df = df.select_dtypes(include=["int64","Float64"])
print("\n Numerical Columns")
print(numerical_df.columns.tolist())

# Correlation Matrix 
correlation = numerical_df.corr()
print("\nCorrelation Matrix")
print(correlation.round(2))
# # Heatmap
plt.figure(figsize=(14,10))

sns.heatmap(correlation,annot=True,cmap="coolwarm",linewidths=0.5,fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()
