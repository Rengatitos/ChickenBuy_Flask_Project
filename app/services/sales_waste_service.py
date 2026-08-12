from datetime import date
from decimal import Decimal, InvalidOperation
from uuid import uuid4
from app.extensions import db
from app.models import Sale, WasteRecord
from app.repositories.product_repository import ProductRepository
from app.services.inventory_service import InventoryService

class SalesWasteService:
    @staticmethod
    def _positive_quantity(value):
        try:
            quantity = Decimal(str(value))
        except (InvalidOperation, ValueError, TypeError):
            raise ValueError('Quantity must be numeric.')
        if quantity <= 0:
            raise ValueError('Quantity must be greater than zero.')
        return quantity

    @staticmethod
    def _parse_date(value, field_name):
        if isinstance(value, date):
            return value
        try:
            return date.fromisoformat(str(value))
        except (TypeError, ValueError):
            raise ValueError(f'{field_name} must be a valid date in YYYY-MM-DD format.')

    @staticmethod
    def record_sale(product_id, quantity, sale_date, user_id):
        product = ProductRepository.get(product_id)
        if not product or not product.active:
            raise LookupError('Product not found or inactive.')
        quantity = SalesWasteService._positive_quantity(quantity)
        sale_date = SalesWasteService._parse_date(sale_date, 'Sale date')
        inventory = InventoryService.get_inventory(product_id)
        if not inventory:
            raise LookupError('Inventory configuration is missing for this product.')
        try:
            InventoryService.ensure_sufficient(inventory, quantity)
            sale = Sale(id=str(uuid4()), product_id=product.id, quantity=quantity, sale_date=sale_date, recorded_by=user_id)
            db.session.add(sale)
            InventoryService.decrease_inventory(inventory, quantity)
            db.session.commit()
            return sale
        except Exception:
            db.session.rollback()
            raise

    @staticmethod
    def record_waste(product_id, quantity, reason, waste_date, user_id):
        product = ProductRepository.get(product_id)
        if not product or not product.active:
            raise LookupError('Product not found or inactive.')
        quantity = SalesWasteService._positive_quantity(quantity)
        if not str(reason or '').strip():
            raise ValueError('Waste reason is required.')
        waste_date = SalesWasteService._parse_date(waste_date, 'Waste date')
        inventory = InventoryService.get_inventory(product_id)
        if not inventory:
            raise LookupError('Inventory configuration is missing for this product.')
        try:
            InventoryService.ensure_sufficient(inventory, quantity)
            record = WasteRecord(id=str(uuid4()), product_id=product.id, quantity=quantity, reason=str(reason).strip(), waste_date=waste_date, recorded_by=user_id)
            db.session.add(record)
            InventoryService.decrease_inventory(inventory, quantity)
            db.session.commit()
            return record
        except Exception:
            db.session.rollback()
            raise
