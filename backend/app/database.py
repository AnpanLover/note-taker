from datetime import datetime

from .models import NoteDB

database_dummy: dict[int, NoteDB] = {
    1: NoteDB(
        note_id=1,
        title="Hello World",
        last_edited=datetime.now(),
        date_created=datetime.now()
    ),
    2: NoteDB(
        note_id=2,
        title="HUSS HUSS HUSS",
        content="In this town, everyone goes partying except me. HUSS HUSS HUSS",
        last_edited=datetime.now(),
        date_created=datetime(2026, 11, 20)
    ),
    4: NoteDB(
        note_id=4,
        title="Created at 2000-10-10",
        last_edited=datetime(2000,10,10, 2),
        date_created=datetime(2000,10,10),
        archived=True
    ),
    5: NoteDB(
        note_id=5,
        title="Created at 2015-05-11",
        last_edited=datetime(2015,5,11, 22,33),
        date_created=datetime(2015,5,11),
    ),
    6: NoteDB(
        note_id=6,
        title="Created at 2020-05-11",
        last_edited=datetime(2020,5,11, 6,50),
        date_created=datetime(2020,5,11),
    ),
}
