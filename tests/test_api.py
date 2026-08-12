def test_health(client):
    assert client.get('/health').json == {'status': 'ok'}

def test_missing_product_recommendation(client, users):
    client.post('/login', data={'email': users['purchasing'].email, 'password': users['password']})
    r = client.get('/recommendations/not-found')
    assert r.status_code == 404

def test_sensitive_password_not_returned(client, users):
    r = client.post('/login', json={'email': users['inventory'].email, 'password': users['password']})
    assert 'password_hash' not in r.get_data(as_text=True)
    assert 'password' not in r.get_data(as_text=True).lower()
