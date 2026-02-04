from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    r = client.get("/")
    assert r.status_code == 200

def test_generate():
    r = client.post(
        "/api/v1/generate",
        params={"prompt": "国漫风格少年剑客"}
    )
    assert r.status_code == 200