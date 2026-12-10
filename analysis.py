"""Analyze data/sales.csv and save charts to charts/ (same views as the Power BI / Tableau dashboard)."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BLUE, ORANGE, GREEN, RED = "#2E6FD8", "#F28E2B", "#3FA34D", "#D64545"
plt.rcParams.update({"figure.dpi": 120, "axes.spines.top": False, "axes.spines.right": False})

df = pd.read_csv("data/sales.csv", parse_dates=["OrderDate"])


def money(x):
    return f"{x / 1e6:.1f}M" if x >= 1e6 else f"{x / 1e3:.0f}K"


def save(fig, name):
    fig.tight_layout()
    fig.savefig(f"charts/{name}.png")
    plt.close(fig)


# KPIs
kpis = {
    "Total Sales (EGP)": df.Sales.sum(),
    "Total Profit (EGP)": df.Profit.sum(),
    "Profit Margin": df.Profit.sum() / df.Sales.sum(),
    "Orders": len(df),
    "Avg Order Value (EGP)": df.Sales.mean(),
}
for k, v in kpis.items():
    print(f"{k:24s}: {v:.1%}" if k == "Profit Margin" else f"{k:24s}: {v:,.0f}")

# 1) Monthly sales trend
monthly = df.set_index("OrderDate").resample("ME")[["Sales", "Profit"]].sum()
fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(monthly.index.strftime("%b"), monthly.Sales / 1e6, marker="o", color=BLUE, label="Sales")
ax.plot(monthly.index.strftime("%b"), monthly.Profit / 1e6, marker="o", color=GREEN, label="Profit")
ax.set_title("Monthly Sales & Profit — 2024")
ax.set_ylabel("EGP (millions)")
ax.legend(frameon=False)
save(fig, "1_monthly_trend")

# 2) Sales by category
cat = df.groupby("Category").Sales.sum().sort_values()
fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.barh(cat.index, cat.values, color=BLUE)
ax.bar_label(bars, labels=[money(v) for v in cat.values], padding=4)
ax.set_title("Sales by Category")
ax.set_xticks([])
save(fig, "2_sales_by_category")

# 3) Sales by city
city = df.groupby("City").Sales.sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(9, 4))
bars = ax.bar(city.index, city.values, color=ORANGE)
ax.bar_label(bars, labels=[money(v) for v in city.values], padding=3, fontsize=8)
ax.set_title("Sales by City")
ax.set_yticks([])
plt.xticks(rotation=30)
save(fig, "3_sales_by_city")

# 4) Profit margin by category
margin = (df.groupby("Category").Profit.sum() / df.groupby("Category").Sales.sum()).sort_values()
fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.barh(margin.index, margin.values * 100, color=[RED if m < 0.1 else GREEN for m in margin])
ax.bar_label(bars, labels=[f"{m:.1%}" for m in margin], padding=4)
ax.set_title("Profit Margin by Category")
ax.set_xticks([])
save(fig, "4_profit_margin_by_category")

# 5) Share by customer segment
seg = df.groupby("Segment").Sales.sum()
fig, ax = plt.subplots(figsize=(5, 5))
ax.pie(seg, labels=seg.index, autopct="%1.0f%%", colors=[BLUE, ORANGE, GREEN],
       wedgeprops={"width": 0.45, "edgecolor": "white"})
ax.set_title("Sales Share by Segment")
save(fig, "5_segment_share")

# 6) Payment method usage
pay = df.PaymentMethod.value_counts().sort_values()
fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.barh(pay.index, pay.values, color=BLUE)
ax.bar_label(bars, padding=4)
ax.set_title("Number of Orders by Payment Method")
ax.set_xticks([])
save(fig, "6_payment_methods")

# Combined dashboard
fig = plt.figure(figsize=(16, 10))
fig.suptitle(f"Sales Dashboard 2024  |  Sales {money(kpis['Total Sales (EGP)'])} EGP  •  "
             f"Profit {money(kpis['Total Profit (EGP)'])} EGP  •  Margin {kpis['Profit Margin']:.1%}  •  "
             f"{kpis['Orders']:,} orders", fontsize=15, fontweight="bold")
g = fig.add_gridspec(2, 3)
a = fig.add_subplot(g[0, :2]); a.plot(monthly.index.strftime("%b"), monthly.Sales / 1e6, marker="o", color=BLUE); a.set_title("Monthly Sales (M EGP)")
b = fig.add_subplot(g[0, 2]); b.pie(seg, labels=seg.index, autopct="%1.0f%%", colors=[BLUE, ORANGE, GREEN], wedgeprops={"width": 0.45}); b.set_title("Segment Share")
c = fig.add_subplot(g[1, 0]); c.barh(cat.index, cat.values / 1e6, color=BLUE); c.set_title("Sales by Category (M EGP)")
d = fig.add_subplot(g[1, 1]); d.bar(city.index, city.values / 1e6, color=ORANGE); d.set_title("Sales by City (M EGP)"); d.tick_params(axis="x", rotation=45)
e = fig.add_subplot(g[1, 2]); e.barh(margin.index, margin.values * 100, color=GREEN); e.set_title("Profit Margin by Category (%)")
save(fig, "0_dashboard")
print("Charts saved to charts/")
