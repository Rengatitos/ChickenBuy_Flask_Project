from datetime import date, timedelta
from tests.conftest import login
from app.extensions import db
from app.models import Sale, Inventory, WasteRecord

def test_inventory_dashboard_calculates_consumption(client, app, users, product):
    login(client, users['inventory'].email, users['password'])
    with app.app_context():
        db.session.add(Sale(product_id=product.id, quantity=30, sale_date=date(2026,8,1), recorded_by=users['inventory'].id))
        db.session.add(WasteRecord(product_id=product.id, quantity=10, reason='Test', waste_date=date(2026,8,2), recorded_by=users['inventory'].id))
        db.session.commit()
    r = client.get('/inventory')
    assert r.status_code == 200
    item = r.json['inventory'][0]
    assert item['average_daily_consumption'] == 40 / 30
    assert item['estimated_days_of_stock'] == 20 / (40 / 30)

def test_zero_consumption_safe(client, app, users, product):
    login(client, users['inventory'].email, users['password'])
    r = client.get('/inventory')
    assert r.status_code == 200
    assert r.json['inventory'][0]['estimated_days_of_stock'] is None
    assert r.json['inventory'][0]['status'] == 'HEALTHY'

def test_zero_inventory_is_critical(client, app, users, product):
    with app.app_context():
        db.session.get(Inventory, 'inv-test').quantity = 0
        db.session.commit()
    login(client, users['inventory'].email, users['password'])
    r = client.get('/inventory')
    assert r.status_code == 200
    assert r.json['inventory'][0]['status'] == 'CRITICAL'

def test_at_risk_status(client, app, users, product):
    login(client, users['inventory'].email, users['password'])
    with app.app_context():
        db.session.add(Sale(product_id=product.id, quantity=200, sale_date=date(2026,8,1), recorded_by=users['inventory'].id))
        db.session.commit()
    r = client.get('/inventory')
    assert r.json['inventory'][0]['status'] == 'AT_RISK'
