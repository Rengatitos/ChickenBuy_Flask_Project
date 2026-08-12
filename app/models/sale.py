import uuid
from datetime import date, datetime, timezone
from app.extensions import db

class Sale(db.Model):
    __tablename__ = 'sales'
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    product_id = db.Column(db.String(36), db.ForeignKey('products.id', ondelete='CASCADE'), nullable=False, index=True)
    quantity = db.Column(db.Numeric(12, 3), nullable=False)
    sale_date = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))
    recorded_by = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)

    product = db.relationship('Product', back_populates='sales')
    user = db.relationship('User')
