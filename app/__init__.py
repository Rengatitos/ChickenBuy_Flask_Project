import os
from flask import Flask, jsonify, redirect, request, session, url_for
from sqlalchemy import event
from app.config import Config
from app.extensions import db
from app.models import *  # noqa
from app.controllers.auth_controller import auth_bp
from app.controllers.sales_controller import sales_bp
from app.controllers.waste_controller import waste_bp
from app.controllers.inventory_controller import inventory_bp
from app.controllers.purchase_controller import purchase_bp

def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)
    os.makedirs(app.instance_path, exist_ok=True)
    db.init_app(app)

    with app.app_context():
        db.create_all()

    app.register_blueprint(auth_bp)
    app.register_blueprint(sales_bp)
    app.register_blueprint(waste_bp)
    app.register_blueprint(inventory_bp)
    app.register_blueprint(purchase_bp)

    @app.get('/')
    def index():
        if session.get('user_id'):
            return redirect(url_for('inventory.dashboard'))
        return redirect(url_for('auth.login'))

    @app.get('/health')
    def health():
        return {'status': 'ok'}

    @app.errorhandler(400)
    def bad_request(error):
        if request.path.startswith('/api/') or request.is_json:
            return jsonify({'success': False, 'error': error.description or 'Bad request.'}), 400
        return error, 400

    @app.errorhandler(404)
    def not_found(error):
        if request.path.startswith('/api/') or request.is_json:
            return jsonify({'success': False, 'error': 'Resource not found.'}), 404
        return error, 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return jsonify({'success': False, 'error': 'Internal server error.'}), 500

    return app
