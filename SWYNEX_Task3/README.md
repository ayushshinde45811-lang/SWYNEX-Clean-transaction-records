# SWYNEX Task 03 — Build Management KPI Dashboard

## Deliverables
- `SWYNEX_Task3_Management_Dashboard.xlsx` — dashboard, cleaned data, raw input, reconciliation, validation and read-me tabs.
- `cleaned_dashboard_data.csv` — 483 analysis-ready rows.
- `retail-sales-raw.csv` and `data-dictionary.csv` — supplied input references.
- `excluded_rows.csv` — 17 rows excluded after exact duplicate removal due to invalid/missing dates or missing unit price.
- `dashboard-validation-results.csv` — validation log.

## Dashboard
Four KPI cards (Net Sales, Gross Profit, Gross Margin %, Return Rate), monthly sales trend, category profitability chart and regional sales comparison. Month and Region dropdown filters are on the Dashboard sheet. Set both to `All` to reset. Currency is INR (₹); input date range is 01-Jan-2026 to 30-May-2026.

## Cleaning and metric assumptions
Removed 25 exact duplicate rows; excluded 17 remaining rows with invalid/missing dates or missing `unit_price`; standardized region/category labels. 483 valid rows remain. Returned records contribute zero to net sales and cost. Net Sales = quantity × unit_price for non-returned rows. Gross Profit = Net Sales − Cost, where Cost = quantity × unit_cost for non-returned rows. Gross Margin = Gross Profit / Net Sales. Return Rate = returned valid records / all valid records.

## Reconciliation
All-record totals: Net Sales ₹699,180.00; Gross Profit ₹244,662.88; Gross Margin 34.99%; Return Rate 8.07%; 483 valid records. These reconcile to Task 02.

## Validation
See the workbook Validation tab and CSV for overall reconciliation, a January/North filtered subset, no-data region test, and reset-to-All test.

## Limitations
Simulated practice data only. The workbook uses Excel dropdown filters rather than native PivotTable slicers. Open in Microsoft Excel to recalculate formulas and refresh chart display. `Central - No Data Test` is a filter-only test option, not a source-data region.
