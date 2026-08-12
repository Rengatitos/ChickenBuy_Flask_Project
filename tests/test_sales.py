from tests.conftest import login
from app.extensions import db
from app.models import Sale, Inventory

def auth(client, users):
    login(client, users['polleria'].email, users['password'])
    with client.session_transaction() as sess:
        return sess['csrf_token']

def test_valid_sale_updates_inventory(client, app, users, product):
    csrf = auth(client, users)
    r = client.post('/sales', json={'product_id': product.id, 'quantity': 3, 'sale_date': '2026-08-01'}, headers={'X-CSRF-Token': csrf})
    assert r.status_code == 201
    with app.app_context():
        assert float(db.session.get(Inventory, 'inv-test').quantity) == 17
        assert Sale.query.filter_by(product_id=product.id).count() == 1

def test_insufficient_inventory_rejected(client, app, users, product):
    csrf = auth(client, users)
    r = client.post('/sales', json={'product_id': product.id, 'quantity': 25, 'sale_date': '2026-08-01'}, headers={'X-CSRF-Token': csrf})
    assert r.status_code == 400
    with app.app_context():
        inv = db.session.get(Inventory, 'inv-test')
        assert float(inv.quantity) == 20
        assert Sale.query.count() == 0

def test_invalid_quantity_rejected(client, app, users, product):
    csrf = auth(client, users)
    r = client.post('/sales', json={'product_id': product.id, 'quantity': 0, 'sale_date': '2026-08-01'}, headers={'X-CSRF-Token': csrf})
    assert r.status_code == 400
    with app.app_context():
        assert Sale.query.count() == 0

def test_sale_requires_csrf_for_json(client, users, product):
    auth(client, users)
    r = client.post('/sales', json={'product_id': product.id, 'quantity': 1, 'sale_date': '2026-08-01'})
    assert r.status_code == 400
