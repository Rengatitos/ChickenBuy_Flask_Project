from app.models import ReplenishmentSetting

class ReplenishmentRepository:
    @staticmethod
    def get_by_product(product_id):
        return ReplenishmentSetting.query.filter_by(product_id=product_id).first()
