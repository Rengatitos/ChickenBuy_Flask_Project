from flask import Blueprint, jsonify, redirect, render_template, request, url_for
from app.services.authorization_service import AuthorizationService
from app.repositories.product_repository import ProductRepository
from app.services.purchase_recommendation_service import PurchaseRecommendationService
from app.repositories.recommendation_repository import RecommendationRepository
from app.common import current_user

purchase_bp = Blueprint('purchase', __name__)

@purchase_bp.get('/recommendations/<product_id>')
def get_purchase_recommendation(product_id):
    user = current_user()
    if not user:
        return jsonify({'success': False, 'error': 'Authentication required.'}), 401
    if not AuthorizationService.has_permission(user, 'view_recommendation'):
        return jsonify({'success': False, 'error': 'Forbidden.'}), 403
    try:
        recommendation, analysis = PurchaseRecommendationService.calculate_recommendation(product_id, user.id)
        return jsonify({'success': True, 'recommendation': {'id': recommendation.id, 'product_id': product_id, 'recommended_quantity': float(recommendation.recommended_quantity), 'current_inventory': float(recommendation.current_inventory), 'average_daily_consumption': float(recommendation.average_daily_consumption), 'analysis_period_days': recommendation.analysis_period_days, 'replenishment_days': float(recommendation.replenishment_days), 'safety_stock': float(recommendation.safety_stock), 'generated_at': recommendation.generated_at.isoformat()}, 'analysis': {'sales_quantity': float(analysis['sales_quantity']), 'waste_quantity': float(analysis['waste_quantity'])}}), 200
    except LookupError as exc:
        return jsonify({'success': False, 'error': str(exc)}), 404

@purchase_bp.get('/recommendations')
def recommendations_page():
    user = current_user()
    if not user or not AuthorizationService.has_permission(user, 'view_recommendation'):
        return redirect(url_for('auth.login'))
    products = ProductRepository.active_products()
    results = []
    for product in products:
        history = RecommendationRepository.history(product.id, limit=1)
        results.append({'product': product, 'latest': history[0] if history else None})
    return render_template('recommendations.html', products=results)
