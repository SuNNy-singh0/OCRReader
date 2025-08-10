from sqlalchemy import Column, Integer, String, Date, Float, Sequence, Index
from sqlalchemy.sql import func
from app.database import Base
from pydantic import BaseModel
from datetime import date
from typing import Optional

class PdfSaver(Base):
    __tablename__ = "Pdf"
    
    id = Column(Integer, Sequence('order_seq'), primary_key=True)
    ordernumber = Column(String(255))
    orderdate = Column(Date)
    amount = Column(Float)
    createddate = Column(Date, default=func.current_date())
    
    __table_args__ = (
        Index('custom_pdf_id_idx', 'id'),
    )

# Pydantic models for API
class PdfSaverResponse(BaseModel):
    id: int
    ordernumber: Optional[str] = None
    orderdate: Optional[date] = None
    amount: Optional[float] = None
    createddate: Optional[date] = None
    
    class Config:
        from_attributes = True

class PdfSaverCreate(BaseModel):
    ordernumber: Optional[str] = None
    orderdate: Optional[date] = None
    amount: Optional[float] = None
