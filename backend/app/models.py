from datetime import datetime

from pydantic import BaseModel, Field


class Note(BaseModel):
    title: str = Field(max_length=100)
    content: str = ""
    pinned: bool = False
    archived: bool = False


class NoteDB(Note):
    note_id: int = Field(ge=1)
    last_edited: datetime
    date_created: datetime
