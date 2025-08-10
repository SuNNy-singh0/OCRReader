from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.ocr_service import OCRService
from app.services.pdf_service import PdfService
from app.models.pdf_model import PdfSaverResponse
from datetime import date
from typing import List

router = APIRouter()
ocr_service = OCRService()
pdf_service = PdfService()

@router.post("/upload", response_model=PdfSaverResponse)
async def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    try:
        # Extract data using OCR
        extracted_data = await ocr_service.extract_data(file)
        
        # Save to database
        saved_order = pdf_service.save_order(db, extracted_data)
        
        return PdfSaverResponse.from_orm(saved_order)
    except Exception as e:
        print(f"Error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/getorder", response_model=List[PdfSaverResponse])
def get_orders(db: Session = Depends(get_db)):
    orders = pdf_service.get_all_orders(db)
    return [PdfSaverResponse.from_orm(order) for order in orders]

@router.get("/getorderbydate", response_model=List[PdfSaverResponse])
def get_orders_by_date(
    date: date = Query(...),
    db: Session = Depends(get_db)
):
    try:
        orders = pdf_service.get_orders_by_date(db, date)
        return [PdfSaverResponse.from_orm(order) for order in orders]
    except Exception as e:
        print(f"Error: {str(e)}")
        raise HTTPException(status_code=400, detail="Bad request")
