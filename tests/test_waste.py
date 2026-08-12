from tests.conftest import login
from app.extensions import db
from app.models import WasteRecord, Inventory

def auth(client, users):
    login(client, users['polleria'].email, users['password'])
    with client.session_transaction() as sess:
        return sess['csrf_token']

def test_valid_waste_updates_inventory(client, app, users, product):
    csrf = auth(client, users)
    r = client.post('/waste', json={'product_id': product.id, 'quantity': 2, 'reason': 'Quemado', 'waste_date': '2026-08-01'}, headers={'X-CSRF-Token': csrf})
    assert r.status_code == 201
    with app.app_context():
        assert float(db.session.get(Inventory, 'inv-test').quantity) == 18
        assert WasteRecord.query.count() == 1

def test_insufficient_waste_rejected(client, app, users, product):
    csrf = auth(client, users)
    r = client.post('/waste', json={'product_id': product.id, 'quantity': 21, 'reason': 'Quemado', 'waste_date': '2026-08-01'}, headers={'X-CSRF-Token': csrf})
    assert r.status_code == 400
    with app.app_context():
        assert float(db.session.get(Inventory, 'inv-test').quantity) == 20
        assert WasteRecord.query.count() == 0

def test_missing_reason_rejected(client, app, users, product):
    csrf = auth(client, users)
    r = client.post('/waste', json={'product_id': product.id, 'quantity': 1, 'reason': '', 'waste_date': '2026-08-01'}, headers={'X-CSRF-Token': csrf})
    assert r.status_code == 400
    with app.app_context():
        assert WasteRecord.query.count() == 0
