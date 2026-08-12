from datetime import timedelta
from sqlalchemy import func
from app.extensions import db
from app.models import Sale

class SalesRepository:
    @staticmethod
    def total_quantity_since(product_id, start_date, end_date):
        return db.session.query(func.coalesce(func.sum(Sale.quantity), 0)).filter(
            Sale.product_id == product_id,
            Sale.sale_date >= start_date,
            Sale.sale_date <= end_date,
        ).scalar()

    @staticmethod
    def history(product_id, limit=50):
        return Sale.query.filter_by(product_id=product_id).order_by(Sale.sale_date.desc(), Sale.created_at.desc()).limit(limit).all()
