from sqlalchemy.orm import Session
from app.models.pdf_model import PdfSaver
from datetime import date
from typing import List

class PdfService:
    def save_order(self, db: Session, pdf: PdfSaver) -> PdfSaver:
        db.add(pdf)
        db.commit()
        db.refresh(pdf)
        return pdf
    
    def get_all_orders(self, db: Session) -> List[PdfSaver]:
        return db.query(PdfSaver).all()
    
    def get_orders_by_date(self, db: Session, order_date: date) -> List[PdfSaver]:
        return db.query(PdfSaver).filter(PdfSaver.orderdate == order_date).all()
