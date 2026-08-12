from tests.conftest import login


def test_dashboard_requires_authentication(client):
    response = client.get('/dashboard')
    assert response.status_code == 302
    assert '/login' in response.headers['Location']


def test_dashboard_is_available_for_inventory_manager(client, users):
    login(client, users['inventory'].email, users['password'])
    response = client.get('/dashboard')
    assert response.status_code == 200
    assert 'Dashboard de ChickenBuy' in response.get_data(as_text=True)


def test_dashboard_is_available_for_purchasing_manager(client, users):
    login(client, users['purchasing'].email, users['password'])
    response = client.get('/dashboard')
    assert response.status_code == 200
    assert 'Recomendaciones' in response.get_data(as_text=True)