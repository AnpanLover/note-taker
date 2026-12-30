from contextlib import asynccontextmanager
from datetime import UTC, datetime
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, status
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlmodel import and_, or_, select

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
@app.get("/notes/", status_code=status.HTTP_200_OK, response_model=list[NotePublic])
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
@app.post("/notes/", status_code=status.HTTP_201_CREATED, response_model=NotePublic)
async def create_new_note(note: NoteCreate, session: SessionDep):
    note_db = Note.model_validate(note)
    session.add(note_db)
    session.commit()
    session.refresh(note_db)
    return note_db


# delete a note
@app.delete("/notes/{note_id}", status_code=status.HTTP_200_OK, response_model=NotePublic)
async def delete_note(note_id: Annotated[int, Path(ge=1)], session: SessionDep):
    note_db = session.get(Note, note_id)
    if not note_db:
        raise HTTPException(status_code=404, detail="note doesn't existed")
    deleted_note = Note.model_validate(note_db)
    session.delete(note_db)
    session.commit()
    return deleted_note


# edit a note
@app.patch("/notes/{note_id}", status_code=status.HTTP_200_OK, response_model=NotePublic)
async def edit_note(note_id: Annotated[int, Path(ge=1)], note: NoteUpdate, session: SessionDep):
    note_db = session.get(Note, note_id)
    if not note_db:
        raise HTTPException(status_code=404, detail="note doesn't existed")
    update_data = note.model_dump(exclude_unset=True)
    update_data["last_edited"] = datetime.now(UTC) # set last edited up to date
    note_db.sqlmodel_update(update_data)
    session.add(note_db)
    session.commit()
    session.refresh(note_db)
    return note_db


def get_priority_tag(note: Note):
    if note.pinned == True and note.archived == False:
        return 1
    elif note.pinned == False and note.archived == False:
        return 2
    elif note.pinned == True and note.archived == True:
        return 3
    else:
        return 4


def filtering_notes(session: SessionDep, option: dict[str, bool | None]) -> list[Note]:

    statement = select(Note).where(
        or_(
            # this filter only pinned
            and_(
                Note.pinned == True,
                Note.archived == False,
                not option["hide_pinned"]
            ),
            # this filter only archived
            and_(
                Note.archived == True,
                Note.pinned == False,
                not option["hide_archived"]
            ),
            # this filter only regular
            and_(
                Note.pinned == False,
                Note.archived == False,
                not option["hide_regular"]
            ),
            # this filter both pinned and archived
            and_(
                Note.pinned == True,
                Note.archived == True,
                not option["hide_pinned"],
                not option["hide_archived"]
            )
        )
    )


    # return as List of Note
    return list(session.exec(statement).all())
