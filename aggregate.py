import pandas as pd
import matplotlib.pyplot as plt

print(" ")
print("--- Exercise 1: Revenue by Region ---")

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
df["month"] = df["order_date"].dt.month

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
by_region["aov"] = by_region["revenue"] / by_region["order_id"] # calculating average order value (aov)
print(by_region.sort_values("aov", ascending=False))
by_region = (df.groupby("region")["revenue"].sum().reset_index().sort_values('revenue', ascending=False))
print(by_region)

# Bar-Chart -> Never use a pie chart for >4 slices--use a bar chart **always**
# Line Chart -> X-axis order must matter
# Histogram -> Bins dictate the story
# Scatter -> Use to spot outliers

plt.figure(figsize=(10,5))
plt.bar(by_region["region"], by_region["revenue"], color="#fbbf24")
plt.title('Total Revenue by Region')
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

print(" ")
print("--- Exercise 2: Monthly Revenue Trend ---")

monthly = df.groupby('month')['revenue'].sum().reset_index()
plt.plot(monthly["month"], monthly["revenue"], marker="o", linewidth=2, color="#60a5fa") # always marker='o' when using less than 20 data points
plt.title("Monthly Revenue Trend")
plt.savefig("charts/q2_monthly_trend.png")
plt.show()
# seaborn recommended for capstone, matplotlib still works though

print(" ")
print("--- Exercise 3: Order Size Distribution ---")



print(" ")
print("--- Exercise 4: Your Own Business Question ---")



print(" ")
print("--- Exercise 5: Seaborn Version ---")



print(" ")
print("--- Exercise 6: Multiple Aggregations ---")



print(" ")
print("--- Exercise 7: Notebook Tidy-Up ---")

