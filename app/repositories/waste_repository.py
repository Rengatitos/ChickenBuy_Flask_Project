from sqlalchemy import func
from app.extensions import db
from app.models import WasteRecord

class WasteRepository:
    @staticmethod
    def total_quantity_since(product_id, start_date, end_date):
        return db.session.query(func.coalesce(func.sum(WasteRecord.quantity), 0)).filter(
            WasteRecord.product_id == product_id,
            WasteRecord.waste_date >= start_date,
            WasteRecord.waste_date <= end_date,
        ).scalar()

    @staticmethod
    def history(product_id, limit=50):
        return WasteRecord.query.filter_by(product_id=product_id).order_by(WasteRecord.waste_date.desc(), WasteRecord.created_at.desc()).limit(limit).all()
