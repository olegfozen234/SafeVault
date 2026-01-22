from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_register_validation():
    response = client.post("/register?username=a&password=123&role=user")
    assert response.status_code == 400

def test_sql_injection_attempt():
    response = client.post("/login?username=' OR 1=1 --&password=test")
    assert response.status_code == 401
