from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.auth import get_current_user
from app.database import get_session
from app.models import Genre
from app.schemas.genre import GenreCreate, GenreRead, GenreUpdate

router = APIRouter(prefix="/genres", tags=["genres"])

SessionDep = Annotated[Session, Depends(get_session)]
# Write endpoints require a logged-in user; list and show stay public.
require_user = [Depends(get_current_user)]


def get_genre_or_404(session: Session, genre_id: int) -> Genre:
    genre = session.get(Genre, genre_id)
    if genre is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Genre not found")
    return genre


def ensure_name_available(session: Session, name: str, exclude_id: int | None = None) -> None:
    query = select(Genre).where(Genre.name == name)
    if exclude_id is not None:
        query = query.where(Genre.id != exclude_id)
    if session.exec(query).first() is not None:
        raise HTTPException(status.HTTP_409_CONFLICT, f"Genre '{name}' already exists")


@router.get("/", response_model=list[GenreRead])
def list_genres(session: SessionDep):
    return session.exec(select(Genre)).all()


@router.get("/{genre_id}", response_model=GenreRead)
def show_genre(genre_id: int, session: SessionDep):
    return get_genre_or_404(session, genre_id)


@router.post("/", response_model=GenreRead, status_code=status.HTTP_201_CREATED, dependencies=require_user)
def create_genre(data: GenreCreate, session: SessionDep):
    ensure_name_available(session, data.name)
    genre = Genre.model_validate(data)
    session.add(genre)
    session.commit()
    session.refresh(genre)
    return genre


@router.patch("/{genre_id}", response_model=GenreRead, dependencies=require_user)
def update_genre(genre_id: int, data: GenreUpdate, session: SessionDep):
    genre = get_genre_or_404(session, genre_id)
    changes = data.model_dump(exclude_unset=True)
    if "name" in changes:
        ensure_name_available(session, changes["name"], exclude_id=genre_id)
    genre.sqlmodel_update(changes)
    session.add(genre)
    session.commit()
    session.refresh(genre)
    return genre


@router.delete("/{genre_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=require_user)
def delete_genre(genre_id: int, session: SessionDep):
    genre = get_genre_or_404(session, genre_id)
    # Every movie needs a genre, so a genre still in use can't be deleted.
    if genre.movies:
        raise HTTPException(
            status.HTTP_409_CONFLICT,
            f"Genre is used by {len(genre.movies)} movie(s); reassign or delete them first",
        )
    session.delete(genre)
    session.commit()
