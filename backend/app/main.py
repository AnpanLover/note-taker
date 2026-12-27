from contextlib import asynccontextmanager
from datetime import datetime
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, status
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlmodel import select

from .database import SessionDep, create_db_and_tables
from .models import Note, NoteCreate, NotePublic, NoteUpdate
from .path_directory import FRONTEND_PATH


@asynccontextmanager
async def lifespan(app: FastAPI):
    # print("app started")
    create_db_and_tables()
    yield
    # print("app stopped")


app = FastAPI(lifespan=lifespan)

app.mount("/static", StaticFiles(directory=FRONTEND_PATH), name="static")


# root page
@app.get("/")
async def root():
    return FileResponse(FRONTEND_PATH / "index.html")


# get all note (filtered + sorted)
@app.get("/notes/", status_code=status.HTTP_200_OK, response_model=NotePublic)
async def get_all_notes(
    session: SessionDep,
    hide_pinned: bool | None = None,
    hide_archived: bool | None = None,
    hide_regular: bool | None = None,
):

    # option for filtering_notes()
    option: dict[str, bool | None] = {
        "hide_pinned": hide_pinned,
        "hide_archived": hide_archived,
        "hide_regular": hide_regular,
    }

    # filtered notes
    filtered_notes: list[Note] = filtering_notes(session, option)

    # sorted by last_edited
    sorted_notes: list[Note] = sorted(
        filtered_notes, key=lambda note: note.last_edited.timestamp(), reverse=True
    )
    # sorted by priority: pinned > regular note > pinned archived > archived
    sorted_notes = sorted(sorted_notes, key=get_priority_tag)

    return sorted_notes


# create a note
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


# delete a note
@app.delete("/notes/{note_id}", status_code=status.HTTP_200_OK)
async def delete_note(note_id: Annotated[int, Path(ge=1)]) -> NoteDB:
    if not note_id in database_dummy:
        raise HTTPException(status_code=404, detail="note doesn't existed")
    deleted_note = database_dummy[note_id]
    del database_dummy[note_id]
    return deleted_note


# edit a note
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


def filtering_notes(session: SessionDep, option: dict[str, bool | None]) -> list[Note]:
    # get all notes as list [{note_id: 1}, {note_id: 2}, ...]
    all_notes: list[Note] = list(session.exec(select(Note)).all())

    # filtered notes
    # separate each note into different category as Set: pinned, archived, regular
    # ex: {1, 2, 5, 8,}
    pinned: set[int] = set()
    for note in all_notes:
        if note.pinned == True:
            pinned.add(note.note_id)

    archived: set[int] = set()
    for note in all_notes:
        if note.archived == True:
            archived.add(note.note_id)

    regular: set[int] = set()
    for note in all_notes:
        if note.pinned == False and note.archived == False:
            regular.add(note.note_id)

    # store all note's id ex: {1, 2, 5, 8}
    notes_sets: set[int] = set()
    for note in all_notes:
        notes_sets.add(note.note_id)

    # use Set method to filter each category
    if option["hide_pinned"] == True:
        notes_sets = notes_sets.difference(pinned)
    if option["hide_archived"] == True:
        notes_sets = notes_sets.difference(archived)
    if option["hide_regular"] == True:
        notes_sets = notes_sets.difference(regular)

    # return as List of NoteDB
    return list(filter(lambda note: note.note_id in notes_sets, all_notes))
