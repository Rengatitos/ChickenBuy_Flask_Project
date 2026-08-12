import uuid
from datetime import datetime, timezone
from app.extensions import db

class WasteRecord(db.Model):
    __tablename__ = 'waste_records'
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    product_id = db.Column(db.String(36), db.ForeignKey('products.id', ondelete='CASCADE'), nullable=False, index=True)
    quantity = db.Column(db.Numeric(12, 3), nullable=False)
    reason = db.Column(db.String(255), nullable=False)
    waste_date = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))
    recorded_by = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)

    product = db.relationship('Product', back_populates='waste_records')
    user = db.relationship('User')
