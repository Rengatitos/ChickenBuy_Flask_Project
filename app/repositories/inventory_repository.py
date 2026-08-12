from app.models import Inventory

class InventoryRepository:
    @staticmethod
    def get_by_product(product_id):
        return Inventory.query.filter_by(product_id=product_id).first()
