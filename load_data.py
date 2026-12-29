import pandas as pd
import sqlite3

df = pd.read_csv("data/churn.csv")
print(df.head())
print(df.shape)

df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
print(df.isnull().sum())

# check tenure of customers with missing TotalCharges
print(df[df["TotalCharges"].isnull()]["tenure"])

df["TotalCharges"] = df["TotalCharges"].fillna(0)

print(df.duplicated().sum())

# save the data in a database
conn = sqlite3.connect("data/churn.db")
df.to_sql("customers", conn, if_exists="replace", index=False)

query = """
SELECT Contract, Churn, COUNT(*) AS total
FROM customers
GROUP BY Contract, Churn
"""

result = pd.read_sql(query, conn)
print(result)

conn.close()