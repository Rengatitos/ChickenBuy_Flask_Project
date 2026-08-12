import tempfile
from pathlib import Path
import pytest
from app import create_app
from app.config import Config
from app.extensions import db
from app.models import User, Product, Inventory, ReplenishmentSetting, Sale, WasteRecord, Role
from app.services.authentication_service import AuthenticationService
from datetime import date, timedelta

class TestConfig(Config):
    TESTING = True
    SECRET_KEY = 'test-secret'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False

@pytest.fixture
def app():
    app = create_app(TestConfig)
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def users(app):
    with app.app_context():
        password = 'Password-123!'
        data = {}
        for key, role in [('polleria', Role.POLLERIA_MANAGER), ('inventory', Role.INVENTORY_MANAGER), ('purchasing', Role.PURCHASING_MANAGER)]:
            user = AuthenticationService.create_user(key, f'{key}@test.local', password, role)
            data[key] = user
        db.session.commit()
        return {'password': password, **data}

@pytest.fixture
def product(app, users):
    with app.app_context():
        p = Product(name='Pollo test', unit='unidad', active=True)
        db.session.add(p)
        db.session.flush()
        p.inventory = Inventory(id='inv-test', quantity=20, reorder_threshold=3)
        p.replenishment_setting = ReplenishmentSetting(id='rep-test', analysis_period_days=30, replenishment_days=5, safety_stock=2, stockout_threshold=3)
        db.session.commit()
        return p

def login(client, email, password):
    return client.post('/login', data={'email': email, 'password': password}, follow_redirects=False)
