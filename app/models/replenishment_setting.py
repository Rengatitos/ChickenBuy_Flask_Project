from app.extensions import db

class ReplenishmentSetting(db.Model):
    __tablename__ = 'replenishment_settings'
    id = db.Column(db.String(36), primary_key=True)
    product_id = db.Column(db.String(36), db.ForeignKey('products.id', ondelete='CASCADE'), unique=True, nullable=False)
    analysis_period_days = db.Column(db.Integer, nullable=False)
    replenishment_days = db.Column(db.Numeric(12, 3), nullable=False)
    safety_stock = db.Column(db.Numeric(12, 3), nullable=False)
    stockout_threshold = db.Column(db.Numeric(12, 3), nullable=False)

    product = db.relationship('Product', back_populates='replenishment_setting')
