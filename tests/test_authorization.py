from tests.conftest import login

def test_polleria_can_record_sale(client, users, product):
    login(client, users['polleria'].email, users['password'])
    with client.session_transaction() as sess:
        csrf = sess['csrf_token']
    r = client.post('/sales', json={'product_id': product.id, 'quantity': 1, 'sale_date': '2026-08-01'}, headers={'X-CSRF-Token': csrf})
    assert r.status_code == 201

def test_inventory_manager_cannot_record_sale(client, users, product):
    login(client, users['inventory'].email, users['password'])
    with client.session_transaction() as sess:
        csrf = sess['csrf_token']
    r = client.post('/sales', json={'product_id': product.id, 'quantity': 1, 'sale_date': '2026-08-01'}, headers={'X-CSRF-Token': csrf})
    assert r.status_code == 403

def test_purchasing_can_recommend(client, users, product):
    login(client, users['purchasing'].email, users['password'])
    r = client.get(f'/recommendations/{product.id}')
    assert r.status_code == 200
