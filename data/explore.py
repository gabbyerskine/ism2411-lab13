#Exercise 1
import pandas as pd

df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

#Exercise 2
south = df[df["region"] == "South"]
print(len(south))
print(south.head())

#Exercise 3
print(df.sort_values("revenue", ascending=False).head(5))

#Exercise 4
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())

#Exercise 5
summary = df[["product", "quantity", "revenue"]].copy()
summary["unit_price"] = summary["revenue"] / summary["quantity"]
print(summary.sort_values("unit_price", ascending=False).head(5))

#Exercise 6
by_region = df.groupby("region").agg(
    orders=("revenue", "count"),
    total_revenue=("revenue", "sum"),
    avg_revenue=("revenue", "mean"),
)
print(by_region)

#Exercise 7
top_east = (
    df[df["region"] == "East"][["order_date", "product", "quantity", "revenue"]]
    .assign(unit_price=lambda d: d["revenue"] / d["quantity"])
    .sort_values("revenue", ascending=False)
)
print(top_east.head(10))
top_east.to_csv("data/explored.csv", index=False)

#Exercise 8
by_category = df.groupby("category").agg(
    orders=("revenue", "count"),
    total_quantity=("quantity", "sum"),
    total_revenue=("revenue", "sum"),
)
print(by_category)

#1 A boolean filter checks each row against a true-or-false rule and only keeps the ones that match. It basically acts like a yes-or-no bouncer for your rows.
#2 df["revenue"] gives you a single column as a Series, while df[["revenue"]] keeps it as a 2D DataFrame table. It matters whenever a step or function needs a DataFrame instead of a 1D Series.
#3You can save the steps in a script and re-run them on new data anytime instead of doing the same clicks over and over in Excel.