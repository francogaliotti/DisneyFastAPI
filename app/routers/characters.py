from collections.abc import Sequence
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.auth import get_current_user
from app.database import get_session
from app.models import Character, Movie
from app.schemas.character import CharacterCreate, CharacterRead, CharacterUpdate

router = APIRouter(prefix="/characters", tags=["characters"])

SessionDep = Annotated[Session, Depends(get_session)]
# Write endpoints require a logged-in user; list and show stay public.
require_user = [Depends(get_current_user)]


def get_character_or_404(session: Session, character_id: int) -> Character:
    character = session.get(Character, character_id)
    if character is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Character not found")
    return character


def load_movies(session: Session, movie_ids: list[int]) -> Sequence[Movie]:
    ids = set(movie_ids)
    if not ids:
        return []
    movies = session.exec(select(Movie).where(Movie.id.in_(ids))).all()
    missing = ids - {m.id for m in movies}
    if missing:
        raise HTTPException(
            status.HTTP_422_UNPROCESSABLE_CONTENT,
            f"Movies do not exist: {sorted(missing)}",
        )
    return movies


@router.get("/", response_model=list[CharacterRead])
def list_characters(session: SessionDep):
    return session.exec(select(Character)).all()


@router.get("/{character_id}", response_model=CharacterRead)
def show_character(character_id: int, session: SessionDep):
    return get_character_or_404(session, character_id)


@router.post("/", response_model=CharacterRead, status_code=status.HTTP_201_CREATED, dependencies=require_user)
def create_character(data: CharacterCreate, session: SessionDep):
    character = Character.model_validate(data.model_dump(exclude={"movie_ids"}))
    character.movies = list(load_movies(session, data.movie_ids))
    session.add(character)
    session.commit()
    session.refresh(character)
    return character


@router.patch("/{character_id}", response_model=CharacterRead, dependencies=require_user)
def update_character(character_id: int, data: CharacterUpdate, session: SessionDep):
    character = get_character_or_404(session, character_id)
    changes = data.model_dump(exclude_unset=True)
    if "movie_ids" in changes:
        character.movies = list(load_movies(session, changes.pop("movie_ids")))
    character.sqlmodel_update(changes)
    session.add(character)
    session.commit()
    session.refresh(character)
    return character


@router.delete("/{character_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=require_user)
def delete_character(character_id: int, session: SessionDep):
    character = get_character_or_404(session, character_id)
    # Removing the movies first deletes the rows in the link table.
    character.movies = []
    session.delete(character)
    session.commit()
