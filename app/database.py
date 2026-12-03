from collections.abc import Generator

from sqlmodel import Session, SQLModel, create_engine

SQLITE_FILE_NAME = "disney.db"
DATABASE_URL = f"sqlite:///{SQLITE_FILE_NAME}"

# check_same_thread=False lets FastAPI use the same SQLite connection across threads.
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})


def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session
