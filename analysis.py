import pandas as pd
import sqlite3

conn = sqlite3.connect("data/churn.db")

# check churn for these columns one by one
columns = ["InternetService", "PaymentMethod", "TechSupport"]

for column in columns:
    query = f"""
    SELECT {column}, COUNT(*) AS customers,
           ROUND(AVG(Churn = 'Yes') * 100, 1) AS churn_rate
    FROM customers
    GROUP BY {column}
    """
    print(pd.read_sql(query, conn))

# do new customers leave more?
query = """
SELECT Churn, AVG(tenure) AS avg_months, AVG(MonthlyCharges) AS avg_charges
FROM customers
GROUP BY Churn
"""
print(pd.read_sql(query, conn))

conn.close()