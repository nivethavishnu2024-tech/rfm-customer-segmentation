import pandas as pd

rfm = pd.read_csv("rfm.csv")

with open("insert_rfm.sql", "w") as f:
    for _, r in rfm.iterrows():
        f.write(
            f"INSERT INTO rfm_data VALUES "
            f"({int(r['Customer ID'])}, {int(r['Recency'])}, "
            f"{int(r['Frequency'])}, {round(r['Monetary'], 2)});\n"
        )
    f.write("COMMIT;\n")

print("Done:", len(rfm), "inserts")