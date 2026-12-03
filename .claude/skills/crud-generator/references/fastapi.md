# FastAPI patterns

Use these patterns only when the project has no CRUD of its own to copy.
Assumes SQLAlchemy 2.x + Pydantic v2 + Alembic. If the project uses SQLModel,
use SQLModel classes instead.

## File layout

```text
app/
  models/<model>.py      # SQLAlchemy model
  schemas/<model>.py     # Pydantic schemas
  routers/<model>.py     # APIRouter with the 5 endpoints
  main.py                # include the router here
tests/test_<model>.py
```

## Model

```python
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db import Base

class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id"))
    author: Mapped["Author"] = relationship(back_populates="books")
```

Migration: `alembic revision --autogenerate -m "create books"` then
`alembic upgrade head`.

## Schemas

```python
from pydantic import BaseModel, ConfigDict

class BookBase(BaseModel):
    title: str
    author_id: int

class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title: str | None = None
    author_id: int | None = None

class BookRead(BookBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
```

## Router

```python
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db import get_db

router = APIRouter(prefix="/books", tags=["books"])

def get_or_404(db: Session, book_id: int) -> Book:
    book = db.get(Book, book_id)
    if book is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Book not found")
    return book

@router.get("/", response_model=list[BookRead])
def list_books(db: Session = Depends(get_db)):
    return db.scalars(select(Book)).all()

@router.get("/{book_id}", response_model=BookRead)
def show_book(book_id: int, db: Session = Depends(get_db)):
    return get_or_404(db, book_id)

@router.post("/", response_model=BookRead, status_code=status.HTTP_201_CREATED)
def create_book(data: BookCreate, db: Session = Depends(get_db)):
    book = Book(**data.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

@router.patch("/{book_id}", response_model=BookRead)
def update_book(book_id: int, data: BookUpdate, db: Session = Depends(get_db)):
    book = get_or_404(db, book_id)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(book, field, value)
    db.commit()
    db.refresh(book)
    return book

@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    db.delete(get_or_404(db, book_id))
    db.commit()
```

Register it in `main.py`: `app.include_router(books.router)`.

## How to detect existing operations

Search the routers for decorators on the resource path, e.g.
`@router.get("/{book_id}"`, `@router.post(`, `@app.delete("/books/`.

## Tests

Use `fastapi.testclient.TestClient` with a test database, overriding
`get_db` via `app.dependency_overrides`.
