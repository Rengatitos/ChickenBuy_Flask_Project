from app.models import PurchaseRecommendation

class RecommendationRepository:
    @staticmethod
    def history(product_id, limit=20):
        return PurchaseRecommendation.query.filter_by(product_id=product_id).order_by(PurchaseRecommendation.generated_at.desc()).limit(limit).all()
