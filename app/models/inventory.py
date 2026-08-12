from datetime import datetime, timezone
from decimal import Decimal
from app.extensions import db

class Inventory(db.Model):
    __tablename__ = 'inventories'
    id = db.Column(db.String(36), primary_key=True)
    product_id = db.Column(db.String(36), db.ForeignKey('products.id', ondelete='CASCADE'), unique=True, nullable=False)
    quantity = db.Column(db.Numeric(12, 3), nullable=False, default=0)
    reorder_threshold = db.Column(db.Numeric(12, 3), nullable=False, default=0)
    updated_at = db.Column(db.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    product = db.relationship('Product', back_populates='inventory')

    def set_quantity(self, value):
        value = Decimal(str(value))
        if value < 0:
            raise ValueError('Inventory cannot be negative.')
        self.quantity = value
