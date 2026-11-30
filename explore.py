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

summary = df[["product", "quantity", "revenue"]].copy()
summary["unit_price"] = summary["revenue"] / summary["quantity"]
print(summary.sort_values("unit_price", ascending=False).head(5))

by_region = df.groupby("region").agg(
    orders=("revenue", "count"),
    total_revenue=("revenue", "sum"),
    avg_revenue=("revenue", "mean"),
)
print(by_region)

top_east = (
    df[df["region"] == "East"][["order_date", "product", "quantity", "revenue"]]
    .assign(unit_price=lambda d: d["revenue"] / d["quantity"])
    .sort_values("revenue", ascending=False)
)
print(top_east.head(10))
top_east.to_csv("data/explored.csv", index=False)

by_category = df.groupby("category").agg(
    orders=("revenue", "count"),
    total_quantity=("quantity", "sum"),
    total_revenue=("revenue", "sum"),
)
print(by_category)

by_category = df.groupby("category").agg(
    orders=("revenue", "count"),
    total_quantity=("quantity", "sum"),
    total_revenue=("revenue", "sum"),
)
print(by_category)
