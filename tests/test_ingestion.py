import pytest
from app.services.ingestion import parse_csv
H="order_date,order_id,product,category,region,quantity,revenue,cost,customer\n"
def test_valid_row_parses():
    rows,errors=parse_csv(H+"2026-01-02,A1,Pen,Office,West,2,100,60,Neha\n")
    assert len(rows)==1 and not errors and rows[0]["revenue"]==100
def test_invalid_number_rejected():
    rows,errors=parse_csv(H+"2026-01-02,A1,Pen,Office,West,nope,100,60,Neha\n")
    assert not rows and len(errors)==1
def test_missing_header_fails():
    with pytest.raises(ValueError): parse_csv("id,name\n1,A\n")
