# SWYNEX Data Analyst Internship — Task 01
## Clean transaction records

### Project context
This is a simulated retail profitability exercise using the supplied fictional practice dataset.

### Files
- `retail-sales-raw.csv` — unchanged original input.
- `data-dictionary.xlsx` — supplied field definitions.
- `clean_transactions.py` — reproducible Python/Pandas cleaning script.
- `clean_transactions.csv` — accepted cleaned records.
- `quarantined_records.csv` — records excluded due to invalid dates and/or missing unit prices, with reasons.
- `quality_log.csv` — before/after counts and quality summary.
- `validation_results.csv` — three validation cases and evidence.
- `completed_validation_template.csv` — supplied validation template filled with test results.

### Tools and setup
Python 3, pandas, and openpyxl (only needed to inspect the dictionary workbook).
Install dependencies with: `pip install pandas openpyxl`
Run from the folder containing the files:
`python clean_transactions.py retail-sales-raw.csv`

### Cleaning steps and decisions
1. Read the original CSV without overwriting it.
2. Remove exact duplicate rows using all columns; keep the first copy. Do not remove rows just because amounts match.
3. Parse dates using strict conversion (`errors='coerce'`). Unparseable dates are quarantined.
4. Trim category whitespace and standardize labels to title case.
5. Quarantine rows with missing `unit_price`. If a row has both an invalid date and missing price, count it once in the quarantine total and record both reasons.
6. For accepted records, calculate `sales_amount = quantity * unit_price` only when `returned == 0`. Returned records remain in the clean dataset but have sales_amount set to 0.
7. Preserve `order_id` as text.

### Assumptions and limitations
- Exact duplicates mean rows identical across all supplied columns; first copy is retained.
- Repeated order IDs are inspected. In this dataset the repeated IDs correspond to exact duplicate rows, so exact-duplicate removal resolves them.
- Rows with invalid dates or missing unit prices are quarantined rather than permanently deleted.
- A documented positive-value constraint is checked for quantity and unit_price; the supplied dataset's accepted rows satisfy it. A synthetic negative-price example is used only for validation and is not mixed into the deliverable dataset.
- This is a fictional practice dataset, not real customer or client data.
- No missing unit_cost values were found; unit_cost is retained but not used in the requested sales amount calculation.

### Observed result
- Original records: 525
- Exact duplicate rows removed: 25
- Rows after deduplication: 500
- Invalid dates after deduplication: 10
- Missing unit prices after deduplication: 8
- Rows quarantined (union): 17
- Clean accepted records: 483

### Validation
See `validation_results.csv` and `completed_validation_template.csv` for normal input, missing input, and constraint-violation tests. Do not claim a test passed without its stated evidence.
