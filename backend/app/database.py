from typing import Annotated

from fastapi import Depends
from sqlmodel import Session, SQLModel, create_engine

from .path_directory import DATABASE_PATH

# setup engine
sqlite_file_name = DATABASE_PATH / "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})


# session management
def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
