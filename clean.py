import pandas as pd

df = pd.read_excel("retail_2010_2011.xlsx",
                   sheet_name="Year 2010-2011", usecols="A:H")
print("Before:", df.shape)

df = df.dropna(subset=["Customer ID"])
df = df[~df["Invoice"].astype(str).str.startswith("C")]
df = df[(df["Quantity"] > 0) & (df["Price"] > 0)]
df["Revenue"] = df["Quantity"] * df["Price"]

print("After:", df.shape)
df.to_csv("clean_retail.csv", index=False)