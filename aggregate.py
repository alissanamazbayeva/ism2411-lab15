import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import calendar

df = pd.read_csv("data/clean_sales.csv")

df["order_date"] = pd.to_datetime(df["order_date"])

# ----------------------------------------
# Q1: Revenue by Region
# Which region generates the most revenue?
# ----------------------------------------

region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

print(region_revenue)

plt.figure(figsize=(10, 6))

sns.barplot(
    data=region_revenue,
    x="region",
    y="revenue",
    color="steelblue"
)

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top_region = region_revenue.iloc[0]

print(
    f"{top_region['region']} generated the highest "
    f"revenue at ${top_region['revenue']:,.2f}."
)

# The South region generated the highest total revenue at approximately $610,000.

# ----------------------------------------
# Q2: Monthly Revenue Trend
# Which month generates the most revenue?
# ----------------------------------------

df["month"] = df["order_date"].dt.month

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
    .reset_index()
)

print(monthly_revenue)

plt.figure(figsize=(10, 6))

plt.plot(
    monthly_revenue["month"],
    monthly_revenue["revenue"],
    marker="o",
    color="green",
    linewidth=2
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")

plt.xticks(
    range(1, 13),
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
)

plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_row = monthly_revenue.loc[
    monthly_revenue["revenue"].idxmax()
]

peak_month = int(peak_row["month"])
peak_revenue = peak_row["revenue"]

average_revenue = monthly_revenue["revenue"].mean()

percent_above = (
    (peak_revenue - average_revenue)
    / average_revenue
) * 100

print(
    f"{calendar.month_name[peak_month]} had the highest "
    f"revenue, {percent_above:.2f}% above average."
)

# December had the highest revenue at approximately $200,000,
# which was about 26% above the monthly average.

# ----------------------------------------
# Q3: Order Size Distribution
# What is the typical dollar amount of an order?
# ----------------------------------------


plt.figure(figsize=(10, 6))

plt.hist(
    df["revenue"],
    bins=20,
    color="mediumpurple",
    edgecolor="black"
)

plt.title("Distribution of Order Sizes")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()

plt.savefig("charts/q3_order_distribution.png")
plt.close()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
skewness = df["revenue"].skew()

print(f"Median order size: ${median_order:,.2f}")
print(f"Mean order size: ${mean_order:,.2f}")
print(f"Skewness: {skewness:.2f}")

# The distribution is right-skewed, so the median better
# represents a typical order because a few unusually large
# orders pull the mean upward.

# ----------------------------------------
# Q4: Orders by Day of the Week
# Which day of the week receives the most orders?
# ----------------------------------------

df["day_of_week"] = df["order_date"].dt.day_name()

day_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

daily_orders = (
    df.groupby("day_of_week")
    .size()
    .reindex(day_order, fill_value=0)
)

print(daily_orders)

plt.figure(figsize=(10, 6))

plt.bar(
    daily_orders.index,
    daily_orders.values,
    color="teal"
)

plt.title("Number of Orders by Day of the Week")
plt.xlabel("Day of the Week")
plt.ylabel("Number of Orders")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("charts/q4_custom.png")
plt.close()

print(
    f"{daily_orders.idxmax()} had the most orders "
    f"with {daily_orders.max()} orders."
)

# Thursday had the most orders, so management could
# consider scheduling more employees on Thursdays
# to handle the higher demand.

# Exercise 5 

sns.barplot(
    data=region_revenue,
    x="region",
    y="revenue",
    color="steelblue"
)

# Seaborn lets me use column names directly from
# the DataFrame instead of passing separate data series.
# I used Seaborn for the revenue by region chart in Q1.
# Seaborn made it easier to create the chart because
# I could use column names directly from the DataFrame.

# ----------------------------------------
# Q6: Regional Sales Summary
# Which region has the most orders and
# the highest average order value?
# ----------------------------------------

region_summary = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("revenue", "size")
    )
    .reset_index()
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"]
    / region_summary["order_count"]
)

print(region_summary.round(2))

most_orders = region_summary.loc[
    region_summary["order_count"].idxmax()
]

highest_average = region_summary.loc[
    region_summary["average_order_value"].idxmax()
]

print(
    f"{most_orders['region']} had the most orders "
    f"with {most_orders['order_count']} orders."
)

print(
    f"{highest_average['region']} had the highest "
    f"average order value at "
    f"${highest_average['average_order_value']:,.2f}."
)

# The South region had the most orders with 1,465 orders.
# The North region had the highest average order value at $459.07.