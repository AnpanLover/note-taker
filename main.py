from fastapi import FastAPI
from datetime import date
from uuid import UUID, uuid4
from pydantic import BaseModel

app = FastAPI()

class Note(BaseModel):
    note_id: UUID
    title: str | None = None
    content: str | None = None
    date_created: date
    pinned: bool = False
    archived: bool = False

fake_db: list = [
    Note(note_id=uuid4(), title="Hello World", date_created=date.today()),
    Note(note_id=uuid4(), title="Egg", date_created=date(2026,10,5))
]

@app.get("/")
async def root():
    return fake_db

@app.post("/")
async def create_new_note(note: Note):
    fake_db.append(note)
    return {"note": note}
