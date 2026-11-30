import pandas as pd

df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)
south = df[df["region"] == "South"]
print(len(south))
print(south.head())

print(df.sort_values("revenue", ascending=False).head(5))

big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())
