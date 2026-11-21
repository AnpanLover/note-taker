from fastapi import FastAPI, Path
from fastapi.middleware.cors import CORSMiddleware
from datetime import date
# from uuid import UUID, uuid4
from pydantic import BaseModel

app = FastAPI()

origins = [
    "http://localhost:8000",
    "http://localhost",
    "http://127.0.0.1:57392"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins = origins,
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)

class Note(BaseModel):
    note_id: int
    title: str | None = None
    content: str | None = None
    date_created: date
    pinned: bool = False
    archived: bool = False

fake_db: list = [
    Note(note_id=1, title="Hello World", date_created=date.today()),
    Note(note_id=2, title="Egg", date_created=date(2026,10,5))
]

@app.get("/")
async def root():
    return "Home Page"

@app.get("/notes/")
async def get_all_notes():
    return fake_db

@app.get("/notes/{note_id}")
async def get_specific_note(note_id: int = Path(ge=1)):
    return fake_db[note_id-1]

@app.post("/notes/")
async def create_new_note(note: Note):
    fake_db.append(note)
    return {"note": note}

@app.delete("/notes/{note_id}")
async def delete_note(note_id: int = Path(ge=1, le=len(fake_db))):
    fake_db.pop(note_id-1)
    return fake_db
