import pandas as pd, numpy as np, argparse
from pathlib import Path
def run(path):
    p=Path(path)
    if not p.exists(): raise FileNotFoundError(f"Input file not found: {p}")
    raw=pd.read_csv(p); d=raw.drop_duplicates().copy()
    dates=pd.to_datetime(d.date,errors="coerce"); bad=dates.isna()|d.unit_price.isna()
    excluded=d[bad]; x=d[~bad].copy(); x["date"]=pd.to_datetime(x.date); x["month"]=x.date.dt.to_period("M").astype(str)
    for c in ["category","region"]: x[c]=x[c].astype(str).str.strip().str.title()
    if ((x.quantity<=0)|(x.unit_price<=0)|(x.unit_cost<0)).any(): raise ValueError("Constraint violation")
    x["returned_flag"]=(x.returned==1).astype(int)
    x["net_sales_row"]=np.where(x.returned==0,x.quantity*x.unit_price,0)
    x["cost_row"]=np.where(x.returned==0,x.quantity*x.unit_cost,0)
    x["gross_profit_row"]=x.net_sales_row-x.cost_row
    def kpi(keys):
        a=x.groupby(keys,as_index=False).agg(valid_transactions=("order_id","size"),returned_transactions=("returned_flag","sum"),net_sales=("net_sales_row","sum"),cost=("cost_row","sum"),gross_profit=("gross_profit_row","sum"))
        a["gross_margin_pct"]=np.where(a.net_sales!=0,a.gross_profit/a.net_sales,np.nan); a["return_rate"]=a.returned_transactions/a.valid_transactions
        return a
    x.to_csv("task01_clean_rows_used.csv",index=False); excluded.to_csv("excluded_rows_from_task01.csv",index=False)
    kpi(["month"]).to_csv("monthly_kpis.csv",index=False); kpi(["category"]).to_csv("category_kpis.csv",index=False)
    kpi(["month","category"]).to_csv("monthly_category_kpis.csv",index=False); kpi(["month","region","category"]).to_csv("monthly_region_category_kpis.csv",index=False)
if __name__=="__main__":
    a=argparse.ArgumentParser(); a.add_argument("input",nargs="?",default="retail-sales-raw.csv"); run(a.parse_args().input)
