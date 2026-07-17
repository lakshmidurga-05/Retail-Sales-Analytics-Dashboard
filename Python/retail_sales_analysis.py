# Import the pandas library
import pandas as pd

# Read the dataset
df = pd.read_csv(
    "D:/Retail-Sales-Analytics/Dataset/Sample - Superstore.csv",
    encoding="latin1"
)

# Convert dates
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# Create new columns
df["Order Year"] = df["Order Date"].dt.year
df["Order Month"] = df["Order Date"].dt.month_name()
df["Quarter"] = df["Order Date"].dt.quarter
df["Day Name"] = df["Order Date"].dt.day_name()

duplicates = df.duplicated().sum()

print("Number of duplicate rows:", duplicates)

print(df.head())


#Save the Cleaned Dataset
df.to_csv(
    "D:/Retail-Sales-Analytics/Dataset/Superstore_Cleaned.csv",
    index=False
)
print("Cleaned dataset saved successfully!")

print(df.shape)