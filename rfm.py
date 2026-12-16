import pandas as pd

df = pd.read_csv("clean_retail.csv", parse_dates=["InvoiceDate"])

snapshot = df["InvoiceDate"].max() + pd.Timedelta(days=1)

rfm = df.groupby("Customer ID").agg(
    Recency=("InvoiceDate", lambda x: (snapshot - x.max()).days),
    Frequency=("Invoice", "nunique"),
    Monetary=("Revenue", "sum"),
).reset_index()

print(rfm.shape)
print(rfm.describe().round(1))

rfm.to_csv("rfm.csv", index=False)