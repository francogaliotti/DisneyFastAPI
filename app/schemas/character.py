from pydantic import field_validator
from sqlmodel import Field, SQLModel


class MovieSummary(SQLModel):
    id: int
    title: str


class CharacterBase(SQLModel):
    name: str = Field(min_length=1)
    image: str | None = None
    age: int | None = Field(default=None, ge=0)
    weight: float | None = Field(default=None, gt=0)
    story: str | None = None


class CharacterCreate(CharacterBase):
    movie_ids: list[int] = []


class CharacterUpdate(SQLModel):
    name: str | None = Field(default=None, min_length=1)
    image: str | None = None
    age: int | None = Field(default=None, ge=0)
    weight: float | None = Field(default=None, gt=0)
    story: str | None = None
    # When sent, replaces the character's full list of movies.
    movie_ids: list[int] | None = None

    @field_validator("name", "movie_ids")
    @classmethod
    def not_null(cls, value):
        # These fields are optional to send, but can't be explicitly set to null.
        if value is None:
            raise ValueError("may not be null")
        return value


class CharacterRead(CharacterBase):
    id: int
    movies: list[MovieSummary] = []
