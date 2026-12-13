-- =====================================================
-- RFM CUSTOMER SEGMENTATION
-- =====================================================


-- Remove old view if the script is executed again
DROP VIEW IF EXISTS vw_CustomerRFMSegments;


-- Create RFM customer segmentation view
CREATE VIEW vw_CustomerRFMSegments AS

WITH ReferenceDate AS (

    -- One day after the latest transaction date
    SELECT
        DATE(MAX(InvoiceDate), '+1 day') AS SnapshotDate
    FROM sales_data
),

CustomerRFM AS (

    -- Calculate basic RFM values for every customer
    SELECT
        CustomerID,

        MAX(InvoiceDate) AS LastPurchaseDate,

        COUNT(DISTINCT InvoiceNo) AS Frequency,

        ROUND(SUM(TotalPrice), 2) AS MonetaryValue

    FROM sales_data

    GROUP BY CustomerID
),

RFMValues AS (

    SELECT
        CustomerID,

        CAST(
            JULIANDAY((SELECT SnapshotDate FROM ReferenceDate))
            - JULIANDAY(LastPurchaseDate)
            AS INTEGER
        ) AS Recency,

        Frequency,

        MonetaryValue

    FROM CustomerRFM
),

RFMScores AS (

    SELECT
        CustomerID,
        Recency,
        Frequency,
        MonetaryValue,

        -- Low Recency should receive higher score
        NTILE(4) OVER (
            ORDER BY Recency DESC
        ) AS RecencyScore,

        -- High Frequency should receive higher score
        NTILE(4) OVER (
            ORDER BY Frequency ASC
        ) AS FrequencyScore,

        -- High Monetary value should receive higher score
        NTILE(4) OVER (
            ORDER BY MonetaryValue ASC
        ) AS MonetaryScore

    FROM RFMValues
)

SELECT
    CustomerID,
    Recency,
    Frequency,
    MonetaryValue,

    RecencyScore,
    FrequencyScore,
    MonetaryScore,

    CASE

        WHEN RecencyScore >= 3
             AND FrequencyScore >= 3
             AND MonetaryScore >= 3
        THEN 'Best Customers'

        WHEN RecencyScore >= 3
             AND FrequencyScore >= 2
        THEN 'Loyal Customers'

        WHEN RecencyScore <= 2
             AND FrequencyScore >= 3
        THEN 'At Risk'

        WHEN RecencyScore <= 1
        THEN 'Lost Customers'

        ELSE 'Potential Loyalists'

    END AS RFM_Segment

FROM RFMScores;