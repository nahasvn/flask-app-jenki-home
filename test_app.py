
import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

# Test 1: Home route
def test_home(client):
    response = client.get('/')

    assert response.status_code == 200
    assert response.data == b'<h1>Hello, World!</h1>'

# Test 2: Dynamic user route
def test_greet_user(client):
    response = client.get('/user/Nahas')

    assert response.status_code == 200
    assert response.data == b'<p>Welcome, Nahas!</p>'

# Test 3: API GET request
def test_api_get(client):
    response = client.get('/api/data')

    assert response.status_code == 200
    assert response.json == {
        "status": "running",
        "message": "Send a POST request with JSON"
    }

# Test 4: API POST request
def test_api_post(client):
    payload = {"name": "Nahas", "role": "Developer"}

    response = client.post('/api/data', json=payload)

    assert response.status_code == 201
    assert response.json == {"received": payload}
