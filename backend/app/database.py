from datetime import date

from .models import NoteDB

database_dummy: dict[int, NoteDB] = {
    1: NoteDB(note_id=1, title="Hello World", last_edited=date.today(),date_created=date.today()),
    2: NoteDB(note_id=2, title="HUSS HUSS HUSS", content="In this town, everyone goes partying except me. HUSS HUSS HUSS", last_edited=date.today(), date_created=date(2026, 11, 20)),
    4: NoteDB(note_id=4, title="rock", last_edited=date(2000, 11, 1), date_created=date(2000,10,10), archived=True),
}
