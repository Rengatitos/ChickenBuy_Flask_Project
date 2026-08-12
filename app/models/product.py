import uuid
from app.extensions import db

class Product(db.Model):
    __tablename__ = 'products'
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = db.Column(db.String(120), nullable=False, unique=True)
    unit = db.Column(db.String(30), nullable=False, default='unidad')
    active = db.Column(db.Boolean, nullable=False, default=True)

    inventory = db.relationship('Inventory', back_populates='product', uselist=False, cascade='all, delete-orphan')
    sales = db.relationship('Sale', back_populates='product', cascade='all, delete-orphan')
    waste_records = db.relationship('WasteRecord', back_populates='product', cascade='all, delete-orphan')
    recommendations = db.relationship('PurchaseRecommendation', back_populates='product', cascade='all, delete-orphan')
    replenishment_setting = db.relationship('ReplenishmentSetting', back_populates='product', uselist=False, cascade='all, delete-orphan')
