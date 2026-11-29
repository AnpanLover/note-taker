from datetime import date

from pydantic import BaseModel, Field


class Note(BaseModel):
    title: str | None = None
    content: str | None = None
    pinned: bool = False
    archived: bool = False


class NoteDB(Note):
    note_id: int = Field(ge=1)
    last_edited: date
    date_created: date
