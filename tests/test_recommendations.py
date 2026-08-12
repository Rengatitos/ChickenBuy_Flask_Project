from datetime import date
from tests.conftest import login
from app.extensions import db
from app.models import Sale, WasteRecord, PurchaseRecommendation, Inventory

def test_recommendation_uses_sales_and_waste(client, app, users, product):
    login(client, users['purchasing'].email, users['password'])
    with app.app_context():
        db.session.add(Sale(product_id=product.id, quantity=60, sale_date=date(2026,8,1), recorded_by=users['purchasing'].id))
        db.session.add(WasteRecord(product_id=product.id, quantity=30, reason='Test', waste_date=date(2026,8,2), recorded_by=users['purchasing'].id))
        db.session.commit()
    r = client.get(f'/recommendations/{product.id}')
    assert r.status_code == 200
    payload = r.json
    assert payload['recommendation']['average_daily_consumption'] == 3.0
    # target = 3*5 + 2 = 17, current = 20 => 0
    assert payload['recommendation']['recommended_quantity'] == 0
    with app.app_context():
        assert PurchaseRecommendation.query.count() == 1
        assert float(product.inventory.quantity) == 20

def test_recommendation_positive_when_inventory_low(client, app, users, product):
    with app.app_context():
        db.session.get(Inventory, 'inv-test').quantity = 5
        db.session.add(Sale(product_id=product.id, quantity=60, sale_date=date(2026,8,1), recorded_by=users['purchasing'].id))
        db.session.add(WasteRecord(product_id=product.id, quantity=30, reason='Test', waste_date=date(2026,8,2), recorded_by=users['purchasing'].id))
        db.session.commit()
    login(client, users['purchasing'].email, users['password'])
    r = client.get(f'/recommendations/{product.id}')
    assert r.status_code == 200
    assert r.json['recommendation']['recommended_quantity'] == 12

def test_zero_consumption_returns_zero(client, users, product):
    login(client, users['purchasing'].email, users['password'])
    r = client.get(f'/recommendations/{product.id}')
    assert r.status_code == 200
    assert r.json['recommendation']['recommended_quantity'] == 0

def test_unauthorized_recommendation(client, users, product):
    login(client, users['inventory'].email, users['password'])
    r = client.get(f'/recommendations/{product.id}')
    assert r.status_code == 403
