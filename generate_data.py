"""Generate a sample retail sales dataset (2024) for visualization practice.

Output: data/sales.csv  (one row per order line)
"""
import csv
import random
from datetime import date, timedelta

random.seed(42)

CITIES = {
    "Cairo": ("Greater Cairo", 0.30),
    "Giza": ("Greater Cairo", 0.15),
    "Alexandria": ("North Coast", 0.18),
    "Mansoura": ("Delta", 0.08),
    "Tanta": ("Delta", 0.07),
    "Port Said": ("Canal", 0.06),
    "Ismailia": ("Canal", 0.05),
    "Assiut": ("Upper Egypt", 0.06),
    "Aswan": ("Upper Egypt", 0.05),
}

PRODUCTS = {
    "Electronics": [("Laptop", 18000), ("Smartphone", 9000), ("Headphones", 1200), ("Smartwatch", 3500)],
    "Furniture": [("Office Chair", 2800), ("Desk", 4200), ("Bookshelf", 2100), ("Sofa", 12000)],
    "Clothing": [("T-Shirt", 350), ("Jeans", 900), ("Jacket", 1800), ("Sneakers", 2200)],
    "Groceries": [("Coffee", 280), ("Olive Oil", 320), ("Rice 5kg", 190), ("Tea", 120)],
}
CATEGORY_MARGIN = {"Electronics": 0.12, "Furniture": 0.22, "Clothing": 0.35, "Groceries": 0.15}
SEGMENTS = [("Consumer", 0.55), ("Corporate", 0.30), ("Small Business", 0.15)]
PAYMENTS = [("Cash", 0.35), ("Credit Card", 0.40), ("Vodafone Cash", 0.15), ("InstaPay", 0.10)]
# Seasonality: more sales in Ramadan/Eid (Mar-Apr), back-to-school (Sep) and Black Friday (Nov)
MONTH_WEIGHT = [0.8, 0.8, 1.2, 1.3, 0.9, 1.0, 0.9, 0.9, 1.2, 1.0, 1.5, 1.3]


def pick(weighted):
    items, weights = zip(*weighted)
    return random.choices(items, weights=weights)[0]


def main(rows=2000, out="data/sales.csv"):
    city_weights = [(c, w) for c, (_, w) in CITIES.items()]
    days = [date(2024, 1, 1) + timedelta(d) for d in range(366)]
    day_weights = [MONTH_WEIGHT[d.month - 1] for d in days]

    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["OrderID", "OrderDate", "Month", "City", "Region", "Segment", "Category",
                    "Product", "UnitPrice", "Quantity", "Discount", "Sales", "Profit", "PaymentMethod"])
        for i in range(1, rows + 1):
            d = random.choices(days, weights=day_weights)[0]
            city = pick(city_weights)
            category = random.choice(list(PRODUCTS))
            product, base_price = random.choice(PRODUCTS[category])
            price = round(base_price * random.uniform(0.9, 1.1), 2)
            qty = random.randint(1, 3) if category in ("Electronics", "Furniture") else random.randint(1, 8)
            discount = random.choice([0, 0, 0, 0.05, 0.10, 0.15, 0.20])
            sales = round(price * qty * (1 - discount), 2)
            margin = CATEGORY_MARGIN[category] - discount * 0.8 + random.uniform(-0.05, 0.05)
            profit = round(sales * margin, 2)
            w.writerow([f"ORD-{i:05d}", d.isoformat(), d.strftime("%b"), city, CITIES[city][0],
                        pick(SEGMENTS), category, product, price, qty, discount, sales, profit,
                        pick(PAYMENTS)])
    print(f"Wrote {rows} rows to {out}")


if __name__ == "__main__":
    main()
