import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_home(client):
    response = client.get('/')
    assert response.status_code == 200

def test_get_students(client):
    response = client.get('/students')
    assert response.status_code == 200
    assert isinstance(response.json, list)

def test_add_student(client):
    response = client.post('/students', json={"name": "David"})
    assert response.status_code == 201
    assert response.json["name"] == "David"