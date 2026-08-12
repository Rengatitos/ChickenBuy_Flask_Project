from tests.conftest import login

def test_successful_login(client, users):
    response = login(client, users['polleria'].email, users['password'])
    assert response.status_code == 302

def test_invalid_password(client, users):
    response = login(client, users['polleria'].email, 'wrong')
    assert response.status_code == 401

def test_unknown_user(client, users):
    response = login(client, 'unknown@test.local', users['password'])
    assert response.status_code == 401

def test_logout(client, users):
    login(client, users['polleria'].email, users['password'])
    response = client.post('/logout')
    assert response.status_code == 302
    protected = client.get('/inventory')
    assert protected.status_code == 401

def test_protected_endpoint_without_authentication(client):
    assert client.get('/inventory').status_code == 401
