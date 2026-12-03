from collections.abc import Sequence
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.auth import get_current_user
from app.database import get_session
from app.models import Character, Genre, Movie
from app.schemas.movie import MovieCreate, MovieRead, MovieUpdate

router = APIRouter(prefix="/movies", tags=["movies"])

SessionDep = Annotated[Session, Depends(get_session)]
# Write endpoints require a logged-in user; list and show stay public.
require_user = [Depends(get_current_user)]


def get_movie_or_404(session: Session, movie_id: int) -> Movie:
    movie = session.get(Movie, movie_id)
    if movie is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Movie not found")
    return movie


def ensure_genre_exists(session: Session, genre_id: int) -> None:
    if session.get(Genre, genre_id) is None:
        raise HTTPException(
            status.HTTP_422_UNPROCESSABLE_CONTENT, f"Genre {genre_id} does not exist"
        )


def load_characters(session: Session, character_ids: list[int]) -> Sequence[Character]:
    ids = set(character_ids)
    if not ids:
        return []
    characters = session.exec(select(Character).where(Character.id.in_(ids))).all()
    missing = ids - {c.id for c in characters}
    if missing:
        raise HTTPException(
            status.HTTP_422_UNPROCESSABLE_CONTENT,
            f"Characters do not exist: {sorted(missing)}",
        )
    return characters


@router.get("/", response_model=list[MovieRead])
def list_movies(session: SessionDep):
    return session.exec(select(Movie)).all()


@router.get("/{movie_id}", response_model=MovieRead)
def show_movie(movie_id: int, session: SessionDep):
    return get_movie_or_404(session, movie_id)


@router.post("/", response_model=MovieRead, status_code=status.HTTP_201_CREATED, dependencies=require_user)
def create_movie(data: MovieCreate, session: SessionDep):
    ensure_genre_exists(session, data.genre_id)
    movie = Movie.model_validate(data.model_dump(exclude={"character_ids"}))
    movie.characters = list(load_characters(session, data.character_ids))
    session.add(movie)
    session.commit()
    session.refresh(movie)
    return movie


@router.patch("/{movie_id}", response_model=MovieRead, dependencies=require_user)
def update_movie(movie_id: int, data: MovieUpdate, session: SessionDep):
    movie = get_movie_or_404(session, movie_id)
    changes = data.model_dump(exclude_unset=True)
    if "genre_id" in changes:
        ensure_genre_exists(session, changes["genre_id"])
    if "character_ids" in changes:
        movie.characters = list(load_characters(session, changes.pop("character_ids")))
    movie.sqlmodel_update(changes)
    session.add(movie)
    session.commit()
    session.refresh(movie)
    return movie


@router.delete("/{movie_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=require_user)
def delete_movie(movie_id: int, session: SessionDep):
    movie = get_movie_or_404(session, movie_id)
    # Removing the characters first deletes the rows in the link table.
    movie.characters = []
    session.delete(movie)
    session.commit()
