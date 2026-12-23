import pandas as pd
data = {
    "order_id": [1, 2, 3, 3, 4, 5],
    "customer_id": [101, 102, 101, 101, 103, 104],
    "amount": [500, None, 700, 700, 300, 900]
}
df = pd.DataFrame(data)
df.to_csv("orders.csv", index=False)
df = pd.read_csv("orders.csv")
print("Original Data:")
print(df)
print("\nMissing Values:")
print(df.isna().sum())
print("\nDuplicates:")
print(df.duplicated().sum())
df = df.drop_duplicates()
median_value = df["amount"].median()
df["amount"] = df["amount"].fillna(median_value)
print("\nMedian Used:", median_value)
df["amount"] = pd.to_numeric(df["amount"])
df["order_id"] = df["order_id"].astype(str)
result = df.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count")
)
print("\nFinal Output:")
print(result)




