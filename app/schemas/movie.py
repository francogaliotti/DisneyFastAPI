from datetime import date

from pydantic import field_validator
from sqlmodel import Field, SQLModel


class GenreSummary(SQLModel):
    id: int
    name: str


class CharacterSummary(SQLModel):
    id: int
    name: str


class MovieBase(SQLModel):
    title: str = Field(min_length=1)
    image: str | None = None
    release_date: date | None = None
    rating: int | None = Field(default=None, ge=1, le=5)
    genre_id: int


class MovieCreate(MovieBase):
    character_ids: list[int] = []


class MovieUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1)
    image: str | None = None
    release_date: date | None = None
    rating: int | None = Field(default=None, ge=1, le=5)
    genre_id: int | None = None
    # When sent, replaces the movie's full list of characters.
    character_ids: list[int] | None = None

    @field_validator("title", "genre_id", "character_ids")
    @classmethod
    def not_null(cls, value):
        # These fields are optional to send, but can't be explicitly set to null.
        if value is None:
            raise ValueError("may not be null")
        return value


class MovieRead(MovieBase):
    id: int
    genre: GenreSummary
    characters: list[CharacterSummary] = []
