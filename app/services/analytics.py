from app.models import SaleRecord
def filtered_query(db,start_date=None,end_date=None,region=None):
    q=db.query(SaleRecord)
    if start_date: q=q.filter(SaleRecord.order_date>=start_date)
    if end_date: q=q.filter(SaleRecord.order_date<=end_date)
    if region: q=q.filter(SaleRecord.region==region)
    return q
def build_report(db,start_date=None,end_date=None,region=None):
    rows=filtered_query(db,start_date,end_date,region).all()
    revenue=sum(x.revenue for x in rows); cost=sum(x.cost for x in rows); profit=revenue-cost
    orders=len({x.order_id for x in rows}); months={}; cats={}; regions={}; products={}
    for x in rows:
        m=x.order_date.strftime("%Y-%m"); months[m]=months.get(m,0)+x.revenue
        cats[x.category]=cats.get(x.category,0)+x.revenue
        regions[x.region]=regions.get(x.region,0)+x.revenue
        p=products.setdefault(x.product,{"revenue":0,"quantity":0}); p["revenue"]+=x.revenue; p["quantity"]+=x.quantity
    return {"kpis":{"revenue":round(revenue,2),"cost":round(cost,2),"profit":round(profit,2),"orders":orders,"units_sold":sum(x.quantity for x in rows),"average_order_value":round(revenue/orders,2) if orders else 0,"profit_margin":round(profit/revenue*100,2) if revenue else 0},
    "monthly_revenue":[{"month":k,"revenue":round(v,2)} for k,v in sorted(months.items())],
    "category_revenue":[{"category":k,"revenue":round(v,2)} for k,v in sorted(cats.items())],
    "region_revenue":[{"region":k,"revenue":round(v,2)} for k,v in sorted(regions.items())],
    "top_products":[{"product":k,"revenue":round(v["revenue"],2),"quantity":v["quantity"]} for k,v in sorted(products.items(),key=lambda a:a[1]["revenue"],reverse=True)[:10]],
    "record_count":len(rows)}
