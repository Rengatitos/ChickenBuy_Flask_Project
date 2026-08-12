from decimal import Decimal
from flask import Blueprint, jsonify, redirect, render_template, url_for
from app.services.authorization_service import AuthorizationService
from app.repositories.product_repository import ProductRepository
from app.repositories.recommendation_repository import RecommendationRepository
from app.repositories.sales_repository import SalesRepository
from app.repositories.waste_repository import WasteRepository
from app.services.inventory_analysis_service import InventoryAnalysisService
from app.services.inventory_service import InventoryService
from app.common import current_user

inventory_bp = Blueprint('inventory', __name__)


def _decimal(value):
    return Decimal(str(value or 0))


def _latest_entry(repository, product_id):
    history = repository.history(product_id, limit=1)
    return history[0] if history else None

@inventory_bp.get('/inventory')
def get_inventory():
    user = current_user()
    if not user:
        return jsonify({'success': False, 'error': 'Authentication required.'}), 401
    if not AuthorizationService.has_permission(user, 'view_inventory'):
        return jsonify({'success': False, 'error': 'Forbidden.'}), 403
    items = []
    for product in ProductRepository.active_products():
        try:
            analysis = InventoryAnalysisService.calculate_days_of_stock(product.id)
            items.append({
                'product_id': product.id,
                'product': product.name,
                'unit': product.unit,
                'current_inventory': float(analysis['current_inventory']),
                'average_daily_consumption': float(analysis['average_daily_consumption']),
                'estimated_days_of_stock': None if analysis['estimated_days_of_stock'] is None else float(analysis['estimated_days_of_stock']),
                'status': analysis['status'],
                'stockout_threshold': float(analysis['stockout_threshold']),
            })
        except LookupError:
            items.append({'product_id': product.id, 'product': product.name, 'unit': product.unit, 'current_inventory': 0, 'average_daily_consumption': 0, 'estimated_days_of_stock': None, 'status': 'CRITICAL', 'stockout_threshold': 0})
    return jsonify({'success': True, 'inventory': items})


@inventory_bp.get('/dashboard')
def dashboard():
    user = current_user()
    if not user:
        return redirect(url_for('auth.login'))

    products = ProductRepository.active_products()
    items = []
    summary = {
        'product_count': len(products),
        'critical_count': 0,
        'at_risk_count': 0,
        'healthy_count': 0,
        'total_inventory': Decimal('0'),
        'total_sales': Decimal('0'),
        'total_waste': Decimal('0'),
        'average_daily_consumption': Decimal('0'),
        'recommendation_count': 0,
    }

    for product in products:
        analysis = None
        try:
            analysis = InventoryAnalysisService.calculate_days_of_stock(product.id)
        except LookupError:
            current_inventory = _decimal(InventoryService.get_current_inventory(product.id))
            analysis = {
                'current_inventory': current_inventory,
                'sales_quantity': Decimal('0'),
                'waste_quantity': Decimal('0'),
                'analysis_period_days': None,
                'average_daily_consumption': Decimal('0'),
                'estimated_days_of_stock': None,
                'status': 'CRITICAL' if current_inventory <= 0 else 'HEALTHY',
                'stockout_threshold': Decimal('0'),
            }

        latest_sale = _latest_entry(SalesRepository, product.id)
        latest_waste = _latest_entry(WasteRepository, product.id)
        latest_recommendation = _latest_entry(RecommendationRepository, product.id)

        status = analysis['status']
        if status == 'CRITICAL':
            summary['critical_count'] += 1
        elif status == 'AT_RISK':
            summary['at_risk_count'] += 1
        else:
            summary['healthy_count'] += 1

        summary['total_inventory'] += _decimal(analysis['current_inventory'])
        summary['total_sales'] += _decimal(analysis.get('sales_quantity'))
        summary['total_waste'] += _decimal(analysis.get('waste_quantity'))
        summary['average_daily_consumption'] += _decimal(analysis['average_daily_consumption'])
        if latest_recommendation:
            summary['recommendation_count'] += 1

        items.append({
            'product': product,
            'analysis': analysis,
            'latest_sale': latest_sale,
            'latest_waste': latest_waste,
            'latest_recommendation': latest_recommendation,
        })

    return render_template(
        'dashboard.html',
        user=user,
        items=items,
        summary=summary,
    )

@inventory_bp.get('/inventory/dashboard')
def inventory_dashboard():
    user = current_user()
    if not user or not AuthorizationService.has_permission(user, 'view_inventory'):
        return redirect(url_for('auth.login'))
    items = []
    for product in ProductRepository.active_products():
        try:
            analysis = InventoryAnalysisService.calculate_days_of_stock(product.id)
        except LookupError:
            continue
        items.append({'product': product, **analysis})
    return render_template('inventory.html', items=items)
