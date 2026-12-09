import csv,io
from datetime import date
from fastapi import APIRouter,Depends,HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import SaleRecord
from app.services.analytics import build_report,filtered_query
router=APIRouter(prefix="/api",tags=["reports"])
@router.get("/report")
def report(start_date:date|None=None,end_date:date|None=None,region:str|None=None,db:Session=Depends(get_db)):
    if start_date and end_date and start_date>end_date: raise HTTPException(400,"start_date must be before end_date")
    return build_report(db,start_date,end_date,region)
@router.get("/filters")
def filters(db:Session=Depends(get_db)):
    regions=[x[0] for x in db.query(SaleRecord.region).distinct().order_by(SaleRecord.region).all()]
    dates=db.query(SaleRecord.order_date).order_by(SaleRecord.order_date).all()
    return {"regions":regions,"min_date":dates[0][0].isoformat() if dates else None,"max_date":dates[-1][0].isoformat() if dates else None}
@router.get("/export.csv")
def export(start_date:date|None=None,end_date:date|None=None,region:str|None=None,db:Session=Depends(get_db)):
    if start_date and end_date and start_date>end_date: raise HTTPException(400,"Invalid date range")
    out=io.StringIO(); w=csv.writer(out)
    w.writerow(["order_date","order_id","product","category","region","quantity","revenue","cost","customer","profit"])
    for x in filtered_query(db,start_date,end_date,region).order_by(SaleRecord.order_date):
        w.writerow([x.order_date,x.order_id,x.product,x.category,x.region,x.quantity,x.revenue,x.cost,x.customer,round(x.revenue-x.cost,2)])
    out.seek(0)
    return StreamingResponse(iter([out.getvalue()]),media_type="text/csv",headers={"Content-Disposition":"attachment; filename=business_report.csv"})
