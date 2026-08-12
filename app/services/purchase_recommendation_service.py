from decimal import Decimal
from uuid import uuid4
from app.extensions import db
from app.models import PurchaseRecommendation
from app.repositories.product_repository import ProductRepository
from app.repositories.replenishment_repository import ReplenishmentRepository
from app.services.inventory_analysis_service import InventoryAnalysisService

class PurchaseRecommendationService:
    @staticmethod
    def calculate_recommendation(product_id, requested_by):
        product = ProductRepository.get(product_id)
        if not product or not product.active:
            raise LookupError('Product not found or inactive.')
        setting = ReplenishmentRepository.get_by_product(product_id)
        if not setting or setting.analysis_period_days <= 0 or setting.replenishment_days < 0 or setting.safety_stock < 0:
            raise LookupError('Valid replenishment configuration is missing.')
        analysis = InventoryAnalysisService.calculate_days_of_stock(product_id)
        daily = analysis['average_daily_consumption']
        current = Decimal(str(analysis['current_inventory']))
        replenishment_days = Decimal(str(setting.replenishment_days))
        safety_stock = Decimal(str(setting.safety_stock))
        if daily == 0:
            recommended = Decimal('0')
        else:
            target_stock = daily * replenishment_days + safety_stock
            recommended = max(Decimal('0'), target_stock - current)
        recommendation = PurchaseRecommendation(
            id=str(uuid4()), product_id=product_id,
            recommended_quantity=recommended,
            current_inventory=current,
            average_daily_consumption=daily,
            analysis_period_days=setting.analysis_period_days,
            replenishment_days=replenishment_days,
            safety_stock=safety_stock,
            requested_by=requested_by,
            status='GENERATED',
        )
        try:
            db.session.add(recommendation)
            db.session.commit()
            return recommendation, analysis
        except Exception:
            db.session.rollback()
            raise
