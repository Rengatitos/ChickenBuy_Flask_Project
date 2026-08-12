from app.models import Product

class ProductRepository:
    @staticmethod
    def get(product_id):
        return Product.query.get(product_id)

    @staticmethod
    def active_products():
        return Product.query.filter_by(active=True).order_by(Product.name.asc()).all()
