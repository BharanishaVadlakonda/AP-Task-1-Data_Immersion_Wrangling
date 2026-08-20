import pandas as pd
import numpy as np
import os

df = pd.read_excel("ApexPlanet_DataAnalytics_Dataset.xlsx")
print("Dataset loaded successfully!")
print(df.head())
excel_file = pd.ExcelFile(
    "ApexPlanet_DataAnalytics_Dataset.xlsx"
)
print(excel_file.sheet_names)
df = pd.read_excel(
    "ApexPlanet_DataAnalytics_Dataset.xlsx",
    sheet_name="Sales_Dataset"
)
print("\n========== DATASET INFORMATION ==========")
print("Shape:")
print(df.shape)
print("\nColumns:")
print(df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())
print("\nData types:")
print(df.dtypes)
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())
print("\n========== DUPLICATES ==========")
print("Duplicate records:", df.duplicated().sum())
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)
print("\nStandardized columns:")
print(df.columns.tolist())
df = df.drop_duplicates()
print("\nDuplicates removed.")
print("New shape:", df.shape)
text_columns = df.select_dtypes(
    include="object"
).columns
for column in text_columns:
    df[column] = (
        df[column]
        .astype(str)
        .str.strip()
    )
numeric_columns = df.select_dtypes(
    include=np.number
).columns
for column in numeric_columns:
    if df[column].isnull().sum() > 0:
        df[column] = df[column].fillna(
            df[column].median()
        )
categorical_columns = df.select_dtypes(
    include="object"
).columns
for column in categorical_columns:
    if df[column].isnull().sum() > 0:
        mode_value = df[column].mode()
        if len(mode_value) > 0:
            df[column] = df[column].fillna(
                mode_value[0]
            ) 
possible_date_columns = [
    "date",
    "date_of_birth",
    "purchase_date",
    "order_date",
    "transaction_date"
]
for column in possible_date_columns:
    if column in df.columns:
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )      
if "date_of_birth" in df.columns:
    today = pd.Timestamp.today()
    df["customer_age"] = (
        (today - df["date_of_birth"]).dt.days
        / 365.25
    ).round()   
if "quantity" in df.columns and "price" in df.columns:
    df["total_amount"] = (
        df["quantity"] * df["price"]
    )    
print("\n========== OUTLIER REPORT ==========")
numeric_columns = df.select_dtypes(
    include=np.number
).columns
for column in numeric_columns:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - (1.5 * IQR)
    upper = Q3 + (1.5 * IQR)
    outliers = df[
        (df[column] < lower) |
        (df[column] > upper)
    ]
    print(
        column,
        ":", len(outliers),
        "outliers"
    )
print("\n========== FINAL DATASET ==========")
print("Final shape:")
print(df.shape)
print("\nMissing values:")
print(df.isnull().sum())
print("\nDuplicates:")
print(df.duplicated().sum())
print("\nFinal columns:")
print(df.columns.tolist())
os.makedirs("output", exist_ok=True)
output_file = (
    "output/cleaned_customer_sales_dataset.xlsx"
)
df.to_excel(
    output_file,
    index=False
)
print(
    "\nCleaned dataset saved successfully!"
)
print("File:", output_file)
os.makedirs("reports", exist_ok=True)
data_dictionary = pd.DataFrame({
    "Column_Name": df.columns,
    "Data_Type": [
        str(df[column].dtype)
        for column in df.columns
    ],
    "Missing_Values": [
        df[column].isnull().sum()
        for column in df.columns
    ],
    "Unique_Values": [
        df[column].nunique()
        for column in df.columns
    ]
})
data_dictionary.to_excel(
    "reports/data_dictionary.xlsx",
    index=False
)
print("Data dictionary created successfully!")
