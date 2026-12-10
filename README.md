# Sales Dashboard 2024

A small data-visualization project: a retail sales dataset (2,000 orders across 9 Egyptian cities)
analyzed with Python and visualized as a dashboard (also reproducible in Tableau / Power BI).

**Interactive Tableau dashboard:** https://public.tableau.com/app/profile/youssef.safwat1119/viz/SalesDashboard2024_17969111005860/SalesDashboard2024

![Dashboard](charts/0_dashboard.png)

## Project structure

```
sales-dashboard/
├── data/sales.csv        # the dataset
├── generate_data.py      # script that generates the dataset
├── analysis.py           # KPIs + charts (saved to charts/)
├── charts/               # output charts (PNG)
├── DASHBOARD_GUIDE.md    # step-by-step Tableau / Power BI guide
└── requirements.txt
```

## How to run

```bash
pip install -r requirements.txt
python generate_data.py   # creates data/sales.csv
python analysis.py        # prints KPIs and saves charts/
```

## Key results

| KPI | Value |
|---|---|
| Total Sales | 15.96M EGP |
| Total Profit | 2.26M EGP |
| Profit Margin | 14.1% |
| Orders | 2,000 |

- Electronics leads in sales but has the lowest margin (~7%); Clothing has the highest (~30%).
- Cairo, Alexandria and Giza bring in more than 60% of sales.
- Peaks in March (Ramadan/Eid), September (back to school) and November (Black Friday).

> The dataset is synthetic (generated for practice), not real company data.
