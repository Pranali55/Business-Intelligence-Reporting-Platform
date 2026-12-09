from datetime import date
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from app.database import Base
from app.models import SaleRecord
from app.services.analytics import build_report
def test_kpi_calculation():
    e=create_engine("sqlite://",connect_args={"check_same_thread":False},poolclass=StaticPool);Base.metadata.create_all(e);db=sessionmaker(bind=e)()
    db.add_all([SaleRecord(order_date=date(2026,1,2),order_id="A",product="Pen",category="Office",region="West",quantity=2,revenue=100,cost=60,customer="N"),SaleRecord(order_date=date(2026,1,3),order_id="B",product="Book",category="Books",region="East",quantity=1,revenue=50,cost=20,customer="M")]);db.commit()
    k=build_report(db)["kpis"];assert k["revenue"]==150 and k["profit"]==70 and k["orders"]==2 and k["average_order_value"]==75
    db.close()
