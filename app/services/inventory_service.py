from decimal import Decimal
from app.extensions import db
from app.repositories.inventory_repository import InventoryRepository

class InventoryService:
    @staticmethod
    def get_inventory(product_id):
        return InventoryRepository.get_by_product(product_id)

    @staticmethod
    def get_current_inventory(product_id):
        inventory = InventoryRepository.get_by_product(product_id)
        return Decimal(str(inventory.quantity)) if inventory else None

    @staticmethod
    def ensure_sufficient(inventory, quantity):
        quantity = Decimal(str(quantity))
        available = Decimal(str(inventory.quantity))
        if available < quantity:
            raise ValueError(f'Insufficient inventory. Available: {available}.')

    @staticmethod
    def decrease_inventory(inventory, quantity):
        quantity = Decimal(str(quantity))
        InventoryService.ensure_sufficient(inventory, quantity)
        new_value = Decimal(str(inventory.quantity)) - quantity
        if new_value < 0:
            raise ValueError('Inventory cannot become negative.')
        inventory.quantity = new_value
