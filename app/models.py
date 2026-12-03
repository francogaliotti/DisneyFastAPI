from datetime import date

from sqlmodel import Field, Relationship, SQLModel


class CharacterMovieLink(SQLModel, table=True):
    """Association table for the many-to-many Character <-> Movie relationship."""

    character_id: int | None = Field(
        default=None, foreign_key="character.id", primary_key=True
    )
    movie_id: int | None = Field(default=None, foreign_key="movie.id", primary_key=True)


class Genre(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True, unique=True)
    image: str | None = None

    movies: list["Movie"] = Relationship(back_populates="genre")


class Movie(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(index=True)
    image: str | None = None
    release_date: date | None = None
    rating: int | None = Field(default=None, ge=1, le=5)

    genre_id: int = Field(foreign_key="genre.id")
    genre: Genre = Relationship(back_populates="movies")

    characters: list["Character"] = Relationship(
        back_populates="movies", link_model=CharacterMovieLink
    )


class Character(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    image: str | None = None
    age: int | None = None
    weight: float | None = None
    story: str | None = None

    movies: list[Movie] = Relationship(
        back_populates="characters", link_model=CharacterMovieLink
    )


class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(index=True, unique=True)
    hashed_password: str
    is_active: bool = True
