from fastapi import APIRouter,Depends,File,HTTPException,UploadFile
from sqlalchemy.orm import Session
from app.config import MAX_UPLOAD_BYTES
from app.database import get_db
from app.services.ingestion import parse_csv,save_rows
router=APIRouter(prefix="/api",tags=["data"])
@router.post("/upload")
async def upload(file:UploadFile=File(...),db:Session=Depends(get_db)):
    if not file.filename or not file.filename.lower().endswith(".csv"): raise HTTPException(400,"Upload a .csv file")
    raw=await file.read(MAX_UPLOAD_BYTES+1)
    if len(raw)>MAX_UPLOAD_BYTES: raise HTTPException(413,"CSV exceeds upload size limit")
    try: text=raw.decode("utf-8-sig")
    except UnicodeDecodeError: raise HTTPException(400,"CSV must be UTF-8")
    try: rows,errors=parse_csv(text)
    except ValueError as e: raise HTTPException(400,str(e))
    if not rows: raise HTTPException(400,"No valid rows. "+"; ".join(errors[:5]))
    return {"imported":save_rows(db,rows),"rejected":len(errors),"errors":errors[:20]}
