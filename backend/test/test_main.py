from sqlalchemy.sql.expression import false

from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_get_all_notes():
    response = client.get("/notes/")
    assert response.status_code == 200

def test_post_note():
    response = client.post("/notes/", json={
        "title": "Hello World",
        "content": "Sunshine",
        "archived": False,
        "pinned": False
    })
    assert response.status_code == 201
