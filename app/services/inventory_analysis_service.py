from datetime import date, timedelta
from decimal import Decimal
from app.repositories.sales_repository import SalesRepository
from app.repositories.waste_repository import WasteRepository
from app.repositories.replenishment_repository import ReplenishmentRepository
from app.services.inventory_service import InventoryService

class InventoryAnalysisService:
    @staticmethod
    def consumption(product_id, period_days, end_date=None):
        period_days = int(period_days)
        if period_days <= 0:
            raise ValueError('Analysis period must be positive.')
        end_date = end_date or date.today()
        start_date = end_date - timedelta(days=period_days - 1)
        sales = Decimal(str(SalesRepository.total_quantity_since(product_id, start_date, end_date) or 0))
        waste = Decimal(str(WasteRepository.total_quantity_since(product_id, start_date, end_date) or 0))
        daily = (sales + waste) / Decimal(period_days)
        return {
            'sales_quantity': sales,
            'waste_quantity': waste,
            'analysis_period_days': period_days,
            'average_daily_consumption': daily,
        }

    @staticmethod
    def calculate_days_of_stock(product_id, end_date=None):
        inventory = InventoryService.get_current_inventory(product_id)
        setting = ReplenishmentRepository.get_by_product(product_id)
        if inventory is None or setting is None:
            raise LookupError('Inventory or replenishment configuration is missing.')
        data = InventoryAnalysisService.consumption(product_id, setting.analysis_period_days, end_date)
        daily = data['average_daily_consumption']
        days = None if daily == 0 else inventory / daily
        status = InventoryAnalysisService.classify_stock(inventory, days, setting.stockout_threshold)
        data.update({'current_inventory': inventory, 'estimated_days_of_stock': days, 'status': status, 'stockout_threshold': Decimal(str(setting.stockout_threshold))})
        return data

    @staticmethod
    def classify_stock(current_inventory, days_of_stock, threshold):
        if Decimal(str(current_inventory)) <= 0:
            return 'CRITICAL'
        if days_of_stock is not None and days_of_stock <= Decimal(str(threshold)):
            return 'AT_RISK'
        return 'HEALTHY'
