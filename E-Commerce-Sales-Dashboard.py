import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# ----------------------------
# Generate Dataset
# ----------------------------
np.random.seed(42)

num_rows = 500

categories = [
    'Electronics',
    'Clothing',
    'Home & Kitchen',
    'Books',
    'Beauty'
]

data = {
    "order_date": pd.date_range(
        start="2025-01-01",
        periods=num_rows,
        freq="D"
    ),
    "product_category": np.random.choice(categories, size=num_rows),
    "Quantity": np.random.randint(1, 6, size=num_rows),
    "unit_price": np.round(np.random.uniform(15, 300, size=num_rows), 2)
}

df = pd.DataFrame(data)

df["Total_Revenue"] = df["Quantity"] * df["unit_price"]
df["Month"] = df["order_date"].dt.strftime("%b")

# ----------------------------
# Dashboard Style
# ----------------------------
plt.style.use("ggplot")

fig, (ax1, ax2) = plt.subplots(
    1,
    2,
    figsize=(15, 6)
)

fig.suptitle(
    "E-Commerce Sales Dashboard",
    fontsize=18,
    fontweight="bold",
    color="darkred"
)

# ----------------------------
# Revenue by Category
# ----------------------------
cat_revenue = (
    df.groupby("product_category")["Total_Revenue"]
      .sum()
      .sort_values()
)

bars = ax1.barh(
    cat_revenue.index,
    cat_revenue.values,
    color="steelblue"
)

ax1.set_title(
    "Revenue by Product Category",
    fontsize=13,
    fontweight="bold"
)

ax1.set_xlabel("Revenue ($)")

ax1.xaxis.set_major_formatter(
    FuncFormatter(lambda x, _: f'${x:,.0f}')
)

ax1.grid(axis="x", linestyle="--", alpha=0.6)

# Add value labels
for bar in bars:
    width = bar.get_width()
    ax1.text(
        width + 500,
        bar.get_y() + bar.get_height()/2,
        f'${width:,.0f}',
        va='center',
        fontsize=9
    )

# ----------------------------
# Monthly Revenue
# ----------------------------
monthly_order = [
    "Jan","Feb","Mar","Apr","May","Jun",
    "Jul","Aug","Sep","Oct","Nov","Dec"
]

monthly_revenue = (
    df.groupby("Month")["Total_Revenue"]
      .sum()
      .reindex(monthly_order)
      .dropna()
)

ax2.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    linewidth=3
)

ax2.fill_between(
    monthly_revenue.index,
    monthly_revenue.values,
    alpha=0.25
)

ax2.set_title(
    "Monthly Revenue Trend",
    fontsize=13,
    fontweight="bold"
)

ax2.set_ylabel("Revenue ($)")

ax2.yaxis.set_major_formatter(
    FuncFormatter(lambda x, _: f'${x:,.0f}')
)

ax2.grid(True, linestyle="--", alpha=0.6)

# Annotate points
for x, y in zip(monthly_revenue.index, monthly_revenue.values):
    ax2.text(
        x,
        y + 1000,
        f'${y:,.0f}',
        ha='center',
        fontsize=8
    )

plt.tight_layout(rect=[0, 0, 1, 0.95])

plt.savefig(
    "dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Dashboard generated successfully!")
