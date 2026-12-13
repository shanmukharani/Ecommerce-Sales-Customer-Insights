import pandas as pd
from sqlalchemy import create_engine

# ------------------------------------------
# STEP 1: Load cleaned dataset
# ------------------------------------------

file_path = "../data/cleaned/cleaned_online_retail.csv"

df = pd.read_csv(file_path)

print("Cleaned dataset loaded successfully.")
print("Rows to load:", len(df))


# ------------------------------------------
# STEP 2: Create SQLite database connection
# ------------------------------------------

db_connection_str = "sqlite:///../sql/ecommerce_analytics.db"

db_connection = create_engine(db_connection_str)

print("Database engine created successfully.")


# ------------------------------------------
# STEP 3: Load data into SQL table
# ------------------------------------------

table_name = "sales_data"

try:
    df.to_sql(
        table_name,
        db_connection,
        if_exists="replace",
        index=False
    )

    print(f"Successfully loaded data into SQL table: {table_name}")

except Exception as e:
    print("Error loading data into SQL:", e)


# ------------------------------------------
# STEP 4: Verify SQL data
# ------------------------------------------

query = f"SELECT COUNT(*) AS RowCount FROM {table_name}"

count_result = pd.read_sql(query, db_connection)

print("\n--- SQL Row Count ---")
print(count_result)


query_sample = f"""
SELECT *
FROM {table_name}
LIMIT 5
"""

sample_data = pd.read_sql(query_sample, db_connection)

print("\n--- First 5 SQL Records ---")
print(sample_data)