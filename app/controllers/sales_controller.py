from datetime import date
from flask import Blueprint, jsonify, redirect, render_template, request, session, url_for
from app.services.authorization_service import AuthorizationService
from app.services.sales_waste_service import SalesWasteService
from app.repositories.product_repository import ProductRepository
from app.services.inventory_service import InventoryService
from app.common import current_user, require_csrf_if_needed

sales_bp = Blueprint('sales', __name__)

@sales_bp.get('/sales')
def sales_page():
    user = current_user()
    if not user or not AuthorizationService.has_permission(user, 'record_sale'):
        return redirect(url_for('auth.login'))
    products = ProductRepository.active_products()
    return render_template('sales.html', products=products, today=date.today().isoformat())

@sales_bp.post('/sales')
def record_sale():
    require_csrf_if_needed()
    user = current_user()
    if not user:
        return jsonify({'success': False, 'error': 'Authentication required.'}), 401
    if not AuthorizationService.has_permission(user, 'record_sale'):
        return jsonify({'success': False, 'error': 'Forbidden.'}), 403
    data = request.get_json(silent=True) or request.form
    try:
        record = SalesWasteService.record_sale(data.get('product_id'), data.get('quantity'), data.get('sale_date'), user.id)
        inventory = InventoryService.get_current_inventory(record.product_id)
        if request.is_json:
            return jsonify({'success': True, 'message': 'Sale recorded.', 'sale': {'id': record.id, 'product_id': record.product_id, 'quantity': float(record.quantity), 'sale_date': record.sale_date.isoformat()}, 'current_inventory': float(inventory)}), 201
        return redirect(url_for('sales.sales_page', success='Venta registrada correctamente.'))
    except LookupError as exc:
        return jsonify({'success': False, 'error': str(exc)}), 404
    except ValueError as exc:
        return jsonify({'success': False, 'error': str(exc)}), 400
