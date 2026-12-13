import pandas as pd

# -----------------------------
# STEP 1: Load the dataset
# -----------------------------

file_path = "../data/raw/online_retail.csv"

df = pd.read_csv(file_path)

print("Dataset loaded successfully.")

# -----------------------------
# STEP 2: Basic inspection
# -----------------------------

print("\n--- Dataset Shape ---")
print(df.shape)

print("\n--- Column Names ---")
print(df.columns.tolist())

print("\n--- First 5 Rows ---")
print(df.head())

print("\n--- Dataset Information ---")
df.info()

print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- Duplicate Rows ---")
print(df.duplicated().sum())

print("\n--- Descriptive Statistics ---")
print(df.describe(include="all"))

# ==========================================
# STEP 4: DATA CLEANING
# ==========================================

print("\n========== DATA CLEANING ==========")

# Create a copy so the original DataFrame remains unchanged
df_cleaned = df.copy()

print("Rows before cleaning:", len(df_cleaned))


# ------------------------------------------
# 1. Remove rows with missing CustomerID
# ------------------------------------------

df_cleaned = df_cleaned.dropna(subset=["CustomerID"])

print("After removing missing CustomerID:", len(df_cleaned))


# ------------------------------------------
# 2. Remove rows with missing Description
# ------------------------------------------

df_cleaned = df_cleaned.dropna(subset=["Description"])

print("After removing missing Description:", len(df_cleaned))


# ------------------------------------------
# 3. Remove duplicate rows
# ------------------------------------------

df_cleaned = df_cleaned.drop_duplicates()

print("After removing duplicates:", len(df_cleaned))


# ------------------------------------------
# 4. Convert InvoiceDate to datetime
# ------------------------------------------

df_cleaned["InvoiceDate"] = pd.to_datetime(
    df_cleaned["InvoiceDate"]
)


# ------------------------------------------
# 5. Convert CustomerID to integer
# ------------------------------------------

df_cleaned["CustomerID"] = df_cleaned["CustomerID"].astype(int)


# ------------------------------------------
# 6. Keep valid sales transactions
# ------------------------------------------

df_cleaned = df_cleaned[
    (df_cleaned["Quantity"] > 0) &
    (df_cleaned["UnitPrice"] > 0)
].copy()

print("After removing invalid sales transactions:", len(df_cleaned))


# ------------------------------------------
# 7. Create TotalPrice
# ------------------------------------------

df_cleaned["TotalPrice"] = (
    df_cleaned["Quantity"] * df_cleaned["UnitPrice"]
)


# ------------------------------------------
# 8. Final validation
# ------------------------------------------

print("\n--- Cleaned Dataset Shape ---")
print(df_cleaned.shape)

print("\n--- Cleaned Data Types ---")
print(df_cleaned.dtypes)

print("\n--- Missing Values ---")
print(df_cleaned.isnull().sum())

print("\n--- Duplicate Rows ---")
print(df_cleaned.duplicated().sum())

print("\n--- First 5 Cleaned Rows ---")
print(df_cleaned.head())

# ------------------------------------------
# 9. Save cleaned dataset
# ------------------------------------------

output_path = "../data/cleaned/cleaned_online_retail.csv"

df_cleaned.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully.")
print("Saved to:", output_path)