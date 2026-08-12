import uuid
from datetime import datetime, timezone
from app.extensions import db

class PurchaseRecommendation(db.Model):
    __tablename__ = 'purchase_recommendations'
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    product_id = db.Column(db.String(36), db.ForeignKey('products.id', ondelete='CASCADE'), nullable=False, index=True)
    recommended_quantity = db.Column(db.Numeric(12, 3), nullable=False)
    current_inventory = db.Column(db.Numeric(12, 3), nullable=False)
    average_daily_consumption = db.Column(db.Numeric(12, 6), nullable=False)
    analysis_period_days = db.Column(db.Integer, nullable=False)
    replenishment_days = db.Column(db.Numeric(12, 3), nullable=False)
    safety_stock = db.Column(db.Numeric(12, 3), nullable=False)
    generated_at = db.Column(db.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))
    status = db.Column(db.String(30), nullable=False, default='GENERATED')
    requested_by = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)

    product = db.relationship('Product', back_populates='recommendations')
    user = db.relationship('User')
