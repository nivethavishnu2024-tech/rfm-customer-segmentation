import pandas as pd

rfm = pd.read_csv("rfm.csv")

rfm["R"] = pd.qcut(rfm["Recency"], 5, labels=[5, 4, 3, 2, 1]).astype(int)
rfm["F"] = pd.qcut(rfm["Frequency"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm["M"] = pd.qcut(rfm["Monetary"], 5, labels=[1, 2, 3, 4, 5]).astype(int)


def label(row):
    if row["R"] >= 4 and row["F"] >= 4 and row["M"] >= 4:
        return "Champions"
    if row["R"] >= 3 and row["F"] >= 3:
        return "Loyal"
    if row["R"] >= 4 and row["F"] <= 2:
        return "New / Promising"
    if row["R"] <= 2 and row["F"] >= 4:
        return "At Risk"
    if row["R"] <= 2:
        return "Lost"
    return "Others"


rfm["Segment"] = rfm.apply(label, axis=1)

summary = rfm.groupby("Segment").agg(
    Customers=("Customer ID", "count"),
    Avg_Recency=("Recency", "mean"),
    Avg_Frequency=("Frequency", "mean"),
    Revenue=("Monetary", "sum"),
).round(1)
summary["Revenue_%"] = (summary["Revenue"] / summary["Revenue"].sum() * 100).round(1)

print(summary.sort_values("Revenue", ascending=False))
rfm.to_csv("rfm_segments.csv", index=False)