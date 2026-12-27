from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_get_all_notes():
    response = client.get("/notes/")
    print(response)
