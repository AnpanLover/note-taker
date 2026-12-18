from datetime import date, datetime
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, status
from fastapi.middleware.cors import CORSMiddleware

from .database import database_dummy
from .models import Note, NoteDB

app = FastAPI()

origins = ["http://localhost:8000", "http://localhost", "http://127.0.0.1:57391"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/notes/", status_code=status.HTTP_200_OK)
async def get_all_notes() -> list[NoteDB]:
    # get all notes as list [{note_id: 1}, {note_id: 2}, ...]
    all_notes: list[NoteDB] = list(database_dummy.values())

    # sorted by last_edited
    sorted_notes: list[NoteDB] = sorted(all_notes, key=lambda note: note.last_edited.timestamp(), reverse=True)
    # sorted by pinned > regular note > pinned archived > archived
    sorted_notes = sorted(sorted_notes, key=get_priority_tag)

    return sorted_notes


@app.get("/notes/{note_id}", status_code=status.HTTP_200_OK)
async def get_specific_note(note_id: Annotated[int, Path(ge=1)]) -> NoteDB:
    if not note_id in database_dummy:
        raise HTTPException(status_code=404, detail="note doesn't existed")
    return database_dummy[note_id]


@app.post("/notes/", status_code=status.HTTP_201_CREATED)
async def create_new_note(note: Note) -> NoteDB:
    last_key = max(database_dummy.keys(), default=0) + 1
    convert_for_db: NoteDB = NoteDB(
        note_id=last_key,
        title=note.title,
        content=note.content,
        last_edited=datetime.now(),
        date_created=datetime.now(),
        pinned=note.pinned,
        archived=note.archived,
    )

    database_dummy[last_key] = convert_for_db
    return convert_for_db


@app.delete("/notes/{note_id}", status_code=status.HTTP_200_OK)
async def delete_note(note_id: Annotated[int, Path(ge=1)]) -> NoteDB:
    if not note_id in database_dummy:
        raise HTTPException(status_code=404, detail="note doesn't existed")
    deleted_note = database_dummy[note_id]
    del database_dummy[note_id]
    return deleted_note


@app.patch("/notes/{note_id}", status_code=status.HTTP_200_OK)
async def edit_note(note_id: Annotated[int, Path(ge=1)], note: Note) -> NoteDB:
    if not note_id in database_dummy:
        raise HTTPException(status_code=404, detail="note doesn't existed")
    stored_note = database_dummy[note_id]
    update_data = note.model_dump(exclude_unset=True)
    updated_note = stored_note.model_copy(update=update_data)
    updated_note.last_edited = datetime.now()
    database_dummy[note_id] = updated_note
    return updated_note

def get_priority_tag(note: NoteDB):
    if note.pinned == True and note.archived == False:
        return 1
    elif note.pinned == False and note.archived == False:
        return 2
    elif note.pinned == True and note.archived == True:
        return 3
    else:
        return 4
