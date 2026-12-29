from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

note_id_available: list[int]= []

def test_post_note():
    response = client.post(
        "/notes/",
        json={
            "title": "Hello World",
            "content": "Sunshine",
            "archived": False,
            "pinned": False,
        },
    )
    assert response.status_code == 201

def test_get_all_notes():
    response = client.get("/notes/")
    assert response.status_code == 200
    for note in response.json():
        note_id_available.append(note["note_id"])
    print(note_id_available)


def test_patch_note():
    response = client.patch(
        f"/notes/{note_id_available[0]}",
        json={
            "title": "Goodbye World",
            "pinned": True,
        },
    )
    assert response.status_code == 200

def test_delete_note():
    response = client.delete(f"/notes/{note_id_available[0]}")
    assert response.status_code == 200
