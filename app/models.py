from datetime import datetime
from sqlalchemy import Column,Integer,String,Date,DateTime,Float
from app.database import Base
class SaleRecord(Base):
    __tablename__="sales_records"
    id=Column(Integer,primary_key=True,index=True)
    order_date=Column(Date,index=True,nullable=False)
    order_id=Column(String(80),index=True,nullable=False)
    product=Column(String(160),nullable=False)
    category=Column(String(100),index=True,nullable=False)
    region=Column(String(100),index=True,nullable=False)
    quantity=Column(Integer,nullable=False)
    revenue=Column(Float,nullable=False)
    cost=Column(Float,nullable=False)
    customer=Column(String(160),default="Unknown")
    uploaded_at=Column(DateTime,default=datetime.utcnow)
