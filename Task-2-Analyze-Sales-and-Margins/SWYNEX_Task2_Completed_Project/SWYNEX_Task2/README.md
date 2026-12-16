# SWYNEX Task 02 — Analyze sales and margins

## Objective
Compute net sales and gross profit by month and category, plus gross margin and return rate, using the supplied fictional practice dataset.

## KPI definitions (from SWYNEX reference sheet)
- Net sales = sum(quantity × unit_price) for valid non-returned rows.
- Gross profit = net sales minus sum(quantity × unit_cost) for the same rows.
- Gross margin % = gross profit / net sales; N/A if net sales is zero.
- Return rate = returned valid transactions / all valid transactions.
Returned rows are excluded from sales and cost but included in the return-rate denominator.

## Workflow
1. Preserve the supplied raw CSV.
2. Remove exact duplicate rows, retaining the first.
3. Exclude rows with invalid dates or missing unit_price; retain excluded rows separately.
4. Standardize category and region labels.
5. Calculate KPIs by month, category, month-category, and month-region-category.
6. Record three validation cases in validation_results.csv.

## Reconciliation
- Raw rows: 525
- Exact duplicates: 25
- Rows after deduplication: 500
- Excluded rows: 17
- Valid rows used: 483
- Check: 500 = 483 + 17

## Findings
- Valid transactions: 483; returned valid transactions: 39; return rate: 8.07%.\n- Net sales from valid non-returned rows: 699,180.00.\n- Cost for the same rows: 454,517.12; gross profit: 244,662.88.\n- Highest net-sales category: Home (190,450.00).\n- Highest net-sales month: 2026-03 (150,400.00).\n- Lowest category gross margin (where defined): Office (33.91%).

## Assumptions and limitations
This is a fictional practice dataset. Exact duplicate means identical across all supplied fields. Invalid dates and missing unit prices are excluded from KPI calculations and retained in a separate exclusion file. Gross margin is N/A when net sales is zero. A synthetic constraint-violation case is used only for validation and is not mixed into the supplied dataset.

## Reproduce
Install Python, pandas and numpy: `pip install pandas numpy`
Run: `python analyze_sales.py retail-sales-raw.csv`
