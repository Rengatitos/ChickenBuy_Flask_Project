from datetime import date
from flask import Blueprint, jsonify, redirect, render_template, request, url_for
from app.services.authorization_service import AuthorizationService
from app.services.sales_waste_service import SalesWasteService
from app.repositories.product_repository import ProductRepository
from app.services.inventory_service import InventoryService
from app.common import current_user, require_csrf_if_needed

waste_bp = Blueprint('waste', __name__)

@waste_bp.get('/waste')
def waste_page():
    user = current_user()
    if not user or not AuthorizationService.has_permission(user, 'record_waste'):
        return redirect(url_for('auth.login'))
    return render_template('waste.html', products=ProductRepository.active_products(), today=date.today().isoformat())

@waste_bp.post('/waste')
def record_waste():
    require_csrf_if_needed()
    user = current_user()
    if not user:
        return jsonify({'success': False, 'error': 'Authentication required.'}), 401
    if not AuthorizationService.has_permission(user, 'record_waste'):
        return jsonify({'success': False, 'error': 'Forbidden.'}), 403
    data = request.get_json(silent=True) or request.form
    try:
        record = SalesWasteService.record_waste(data.get('product_id'), data.get('quantity'), data.get('reason'), data.get('waste_date'), user.id)
        inventory = InventoryService.get_current_inventory(record.product_id)
        if request.is_json:
            return jsonify({'success': True, 'message': 'Waste recorded.', 'waste': {'id': record.id, 'product_id': record.product_id, 'quantity': float(record.quantity), 'reason': record.reason, 'waste_date': record.waste_date.isoformat()}, 'current_inventory': float(inventory)}), 201
        return redirect(url_for('waste.waste_page', success='Merma registrada correctamente.'))
    except LookupError as exc:
        return jsonify({'success': False, 'error': str(exc)}), 404
    except ValueError as exc:
        return jsonify({'success': False, 'error': str(exc)}), 400
