from pydantic import field_validator
from sqlmodel import Field, SQLModel


class MovieSummary(SQLModel):
    id: int
    title: str


class GenreBase(SQLModel):
    name: str = Field(min_length=1)
    image: str | None = None


class GenreCreate(GenreBase):
    pass


class GenreUpdate(SQLModel):
    name: str | None = Field(default=None, min_length=1)
    image: str | None = None

    @field_validator("name")
    @classmethod
    def not_null(cls, value):
        # Optional to send, but can't be explicitly set to null.
        if value is None:
            raise ValueError("may not be null")
        return value


class GenreRead(GenreBase):
    id: int
    movies: list[MovieSummary] = []
