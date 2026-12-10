# خطوات عمل الـ Dashboard في Tableau / Power BI

الداتا: `data/sales.csv` — 2000 أوردر مبيعات سنة 2024 في 9 مدن مصرية (14 عمود).

| العمود | المعنى |
|---|---|
| OrderID | رقم الأوردر |
| OrderDate / Month | تاريخ الأوردر والشهر |
| City / Region | المدينة والمنطقة |
| Segment | نوع العميل (Consumer / Corporate / Small Business) |
| Category / Product | الفئة والمنتج |
| UnitPrice, Quantity, Discount | السعر والكمية والخصم |
| Sales, Profit | قيمة البيع والربح (جنيه) |
| PaymentMethod | طريقة الدفع |

---

## أولاً: Tableau Public (مجاني وشغال على Mac و Windows)

1. نزّل Tableau Public من public.tableau.com وافتحه.
2. **Connect → To a File → Text file** واختار `sales.csv`.
3. اتأكد إن `OrderDate` نوعه Date، و `Sales` و `Profit` نوعهم Number.
4. اعمل الـ Sheets دي (كل واحدة Sheet جديدة):

| Sheet | Columns | Rows | Marks |
|---|---|---|---|
| **Monthly Trend** | `MONTH(OrderDate)` | `SUM(Sales)` و `SUM(Profit)` | Line |
| **Sales by Category** | `SUM(Sales)` | `Category` | Bar، Label = Sales، Sort تنازلي |
| **Sales by City** | `City` | `SUM(Sales)` | Bar، Color = Region |
| **Profit Margin** | `Profit Margin` (تحت) | `Category` | Bar، Color = Profit Margin |
| **Segment Share** | — | — | Pie، Color = Segment، Angle = SUM(Sales) |
| **Payment Methods** | `COUNT(OrderID)` | `PaymentMethod` | Bar |

   - **Calculated Field** للـ margin: *Analysis → Create Calculated Field*
     ```
     Profit Margin = SUM([Profit]) / SUM([Sales])
     ```
     وخلي الـ format بتاعه Percentage.
5. **KPIs**: اعمل Sheet فيها `SUM(Sales)` و `SUM(Profit)` و `Profit Margin` و `COUNTD(OrderID)` كـ Text.
6. **Dashboard → New Dashboard**، اسحب الـ Sheets كلها، وزود **Filters** لـ `Region` و `Category` و `Segment` (من الـ Sheet → Show Filter → Apply to all worksheets).
7. **File → Save to Tableau Public** وابعت الرابط.

## ثانياً: Power BI Desktop (Windows بس)

1. **Get Data → Text/CSV** → `sales.csv` → **Load**.
2. اعمل الـ Measures دي (*Modeling → New Measure*):
   ```DAX
   Total Sales   = SUM(sales[Sales])
   Total Profit  = SUM(sales[Profit])
   Profit Margin = DIVIDE([Total Profit], [Total Sales])
   Orders        = COUNTROWS(sales)
   ```
3. الـ Visuals:
   - 4 **Card** للـ KPIs.
   - **Line chart**: X = OrderDate (Month)، Y = Total Sales و Total Profit.
   - **Clustered bar**: Y = Category، X = Total Sales.
   - **Column chart**: X = City، Y = Total Sales.
   - **Bar chart**: Category × Profit Margin.
   - **Donut**: Legend = Segment، Values = Total Sales.
   - **Slicers**: Region و Category و Segment.
4. احفظ الملف `.pbix`.

---

## الـ Insights (تقولها في السيكشن)

- إجمالي المبيعات **16.0 مليون جنيه**، والربح **2.3 مليون** (margin **14.1%**).
- **Electronics** أكتر فئة في المبيعات، بس هي **أقل فئة في الـ margin** (~7%) — مبيعات عالية وربح قليل.
- **Clothing** مبيعاتها أقل بس الـ margin بتاعها هو الأعلى (~30%).
- **القاهرة** لوحدها أكتر من ربع المبيعات، وبعدها إسكندرية والجيزة.
- أعلى شهور: **مارس** (رمضان/العيد) و **نوفمبر** (Black Friday) و **سبتمبر** (رجوع المدارس).
- الـ **Consumer** حوالي 56% من المبيعات.

> لو عايز تشوف نفس الرسومات من غير Tableau/Power BI: الصور جاهزة في فولدر `charts/` (اتعملت بـ Python من `analysis.py`).
