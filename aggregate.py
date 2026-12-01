import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

### Self-Assessment Questions ############################################################################################################

#1# Every chart is self-explanatory and the key findings for each created chart could be found in less than 10 seconds.
#2# Chart 1 -> The South region yielded a total revenue of $605454.95, which is the largest total revenue of all of the regions.
### Chart 2 -> December yielded the largest monthly revenue of all of the months, with a total revenue of $199684.11.
### Chart 3 -> The most common order size distribution, according to the histogram, is approximately 2800 units.
#3# I am still unfamiliar with the extent of seaborn's capabilities and functions, though I do believe that I have enough knowledge of 
### seaborn's functionality to complete the capstone.

##########################################################################################################################################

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

## Exercise 7 Question -> Which region yielded the lowest total revenue?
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
## Exercise 7 Question -> Which month yielded the highest monthly revenue?
print(monthly)
plt.plot(monthly["month"], monthly["revenue"], marker="o", linewidth=2, color="#60a5fa") # always marker='o' when using less than 20 data points
plt.title("Monthly Revenue Trend")
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()
# seaborn recommended for capstone, matplotlib still works though

print(" ")
print("--- Exercise 3: Order Size Distribution ---")
## Exercise 7 Question -> What is the average order size distribution?
plt.figure(figsize=(8,5))
sns.histplot(df["revenue"], bins=20, kde=True, color="#34d399")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)"); plt.ylabel("Count")
plt.tight_layout()
plt.savefig("charts/q3_distribution.png", dpi=150)
plt.show()

print(f"Median order: ${df['revenue'].median():,.2f}")
print(f"Mean order:   ${df['revenue'].mean():,.2f}")
# The distribution is right skewed, therefore the mean is likely larger than the median

print(" ")
print("--- Exercise 4: Your Own Business Question ---")
# Question -> Which category drives the most revenue, and is it the same in each region?
by_category = df.groupby(["product_category", "region"]).agg({"revenue" : "sum", "order_id" : "count"}).reset_index().sort_values(["region", "revenue"], ascending=False)
print(by_category)
# A bar chart was used for this question so any analyst or manager could visibly see the differences in revenue from each category in each region.
plt.figure(figsize=(10, 5))
sns.barplot(data=by_category, x="region", y="revenue", hue="product_category")
plt.title('Revenue per Region by Category')
plt.xlabel("Region"); plt.ylabel("Revenue ($)")
plt.legend(title="Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()
# Answer -> Electronics drives the most revenue, which is consistent in each region, as seen in the bar chart.

print(" ")
print("--- Exercise 5: Seaborn Version ---")
# Replacing figure 1 with a seaborn version:
plt.figure(figsize=(10, 5))
sns.barplot(data=by_region, x="region", y="revenue", color="#fbbf24")
plt.title('Total Revenue by Region')
plt.xlabel('Region'); plt.ylabel('Revenue ($)')
plt.tight_layout
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

print(" ")
print("--- Exercise 6: Multiple Aggregations ---")
per_region = df.groupby("region").agg(total_revenue=('revenue', 'sum'), order_count=('order_id', 'count'))
per_region["aov"] = per_region["total_revenue"] / per_region["order_count"]
print(per_region)
# Highest order count -> South, 1465 orders
# Highest aov -> North, 453.99

print(" ")
print("--- Exercise 7: Notebook Tidy-Up ---")

