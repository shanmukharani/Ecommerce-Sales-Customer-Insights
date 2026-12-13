import sqlite3
import pandas as pd
from sqlalchemy import create_engine


# ------------------------------------------
# Database paths
# ------------------------------------------

database_path = "../sql/ecommerce_analytics.db"
sql_file_path = "../sql/rfm_analysis.sql"


# ------------------------------------------
# Execute RFM SQL script
# ------------------------------------------

connection = sqlite3.connect(database_path)

with open(sql_file_path, "r") as file:
    sql_script = file.read()

connection.executescript(sql_script)

connection.commit()
connection.close()

print("RFM segmentation view created successfully.")


# ------------------------------------------
# Connect using SQLAlchemy for verification
# ------------------------------------------

engine = create_engine(
    "sqlite:///../sql/ecommerce_analytics.db"
)


# ------------------------------------------
# Show first 10 customer segments
# ------------------------------------------

query = """
SELECT *
FROM vw_CustomerRFMSegments
ORDER BY
    RecencyScore DESC,
    FrequencyScore DESC,
    MonetaryScore DESC
LIMIT 10;
"""

rfm_data = pd.read_sql(query, engine)

print("\n--- Sample RFM Customers ---")
print(rfm_data)


# ------------------------------------------
# Count customers in each segment
# ------------------------------------------

segment_query = """
SELECT
    RFM_Segment,
    COUNT(*) AS CustomerCount
FROM vw_CustomerRFMSegments
GROUP BY RFM_Segment
ORDER BY CustomerCount DESC;
"""

segment_counts = pd.read_sql(
    segment_query,
    engine
)

print("\n--- Customer Segment Counts ---")
print(segment_counts)


# ------------------------------------------
# Total customers
# ------------------------------------------

customer_query = """
SELECT COUNT(*) AS TotalCustomers
FROM vw_CustomerRFMSegments;
"""

customer_count = pd.read_sql(
    customer_query,
    engine
)

print("\n--- Total Customers ---")
print(customer_count)