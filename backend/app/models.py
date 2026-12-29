from datetime import UTC, datetime

from sqlmodel import Field, SQLModel


# this one is the base field for all Note* class below
class NoteBase(SQLModel):
    title: str = Field(max_length=100)
    content: str = Field(default="")
    pinned: bool = Field(default=False, index=True)
    archived: bool = Field(default=False, index=True)


# this one stored in database
class Note(NoteBase, table=True):
    note_id: int | None = Field(default=None, ge=1, primary_key=True)
    last_edited: datetime = Field(default_factory=lambda: datetime.now(UTC), index=True)
    date_created: datetime = Field(default_factory=lambda: datetime.now(UTC))


# this one send to client
class NotePublic(NoteBase):
    note_id: int
    last_edited: datetime
    date_created: datetime


# this one receive from client to create note
class NoteCreate(NoteBase):
    pass


# this one revieve from client to update note
class NoteUpdate(SQLModel):
    title: str | None = Field(default=None, max_length=100)
    content: str | None = None
    pinned: bool | None = None
    archived: bool | None = None
