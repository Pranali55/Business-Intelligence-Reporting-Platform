import csv,io
from datetime import date
from app.models import SaleRecord
REQUIRED={"order_date","order_id","product","category","region","quantity","revenue","cost","customer"}
def parse_csv(content):
    reader=csv.DictReader(io.StringIO(content))
    if not reader.fieldnames: raise ValueError("CSV is empty or has no header.")
    headers={h.strip().lower():h for h in reader.fieldnames if h}
    missing=REQUIRED-set(headers)
    if missing: raise ValueError("Missing required columns: "+", ".join(sorted(missing)))
    rows,errors=[],[]
    for n,raw in enumerate(reader,start=2):
        try:
            r={k:(raw.get(v) or "").strip() for k,v in headers.items()}
            dt=date.fromisoformat(r["order_date"]); qty=int(r["quantity"])
            revenue=float(r["revenue"]); cost=float(r["cost"])
            if min(qty,revenue,cost)<0: raise ValueError("numeric values must be non-negative")
            if not all(r[k] for k in ("order_id","product","category","region")): raise ValueError("required text field is blank")
            rows.append(dict(order_date=dt,order_id=r["order_id"][:80],product=r["product"][:160],category=r["category"][:100],region=r["region"][:100],quantity=qty,revenue=revenue,cost=cost,customer=(r["customer"] or "Unknown")[:160]))
        except (ValueError,TypeError,KeyError) as e: errors.append(f"Line {n}: {e}")
    return rows,errors
def save_rows(db,rows):
    db.add_all([SaleRecord(**r) for r in rows]); db.commit(); return len(rows)
