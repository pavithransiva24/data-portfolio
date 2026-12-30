# Sales dashboard (Power BI and DAX), synthetic data

## Build
1. In Power BI Desktop: Get data > Text/CSV > sales.csv. Check `date` is a Date type.
2. Modeling > New table:
   `Dates = CALENDAR(DATE(2025,1,1), DATE(2025,12,31))`
   Then mark it as a date table, and add a column `Month = FORMAT(Dates[Date], "YYYY-MM")`.
3. In Model view, link Dates[Date] to sales[date].
4. New measure, one at a time:

```
Total Revenue = SUM(sales[revenue])
Total Units = SUM(sales[units])
Laser Revenue = CALCULATE([Total Revenue], sales[product] = "Laser")
Revenue Last Month = CALCULATE([Total Revenue], DATEADD(Dates[Date], -1, MONTH))
MoM Change % = DIVIDE([Total Revenue] - [Revenue Last Month], [Revenue Last Month])
```

5. Visuals: two cards (revenue, units), a line chart by Dates[Month], a bar chart by region,
   a table with Month, Total Revenue and MoM Change % (format as %), and a product slicer.

## DAX lessons
- A measure is calculated for whatever the visual or slicer is filtering.
- CALCULATE changes that filter.
- DATEADD shifts the dates, which gives last month's figure.
- DIVIDE avoids divide-by-zero errors.

## Practise
Write (a) average revenue per unit, (b) Selangor revenue, (c) each product's share of total revenue.
