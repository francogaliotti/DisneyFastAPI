import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.models import Character, CharacterMovieLink, Genre, Movie


@pytest.fixture
def genre(session: Session) -> Genre:
    genre = Genre(name="Animation")
    session.add(genre)
    session.commit()
    session.refresh(genre)
    return genre


@pytest.fixture
def characters(session: Session) -> list[Character]:
    chars = [Character(name="Woody"), Character(name="Buzz")]
    session.add_all(chars)
    session.commit()
    for c in chars:
        session.refresh(c)
    return chars


@pytest.fixture
def movie(session: Session, genre: Genre, characters: list[Character]) -> Movie:
    movie = Movie(title="Toy Story", rating=5, genre=genre, characters=characters)
    session.add(movie)
    session.commit()
    session.refresh(movie)
    return movie


# list

def test_list_movies_empty(auth_client: TestClient):
    response = auth_client.get("/movies/")
    assert response.status_code == 200
    assert response.json() == []


def test_list_movies(auth_client: TestClient, movie: Movie):
    response = auth_client.get("/movies/")
    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert body[0]["title"] == "Toy Story"
    assert body[0]["genre"]["name"] == "Animation"
    assert {c["name"] for c in body[0]["characters"]} == {"Woody", "Buzz"}


# show

def test_show_movie(auth_client: TestClient, movie: Movie):
    response = auth_client.get(f"/movies/{movie.id}")
    assert response.status_code == 200
    assert response.json()["id"] == movie.id
    assert response.json()["genre_id"] == movie.genre_id


def test_show_movie_not_found(auth_client: TestClient):
    assert auth_client.get("/movies/999").status_code == 404


# create

def test_create_movie(auth_client: TestClient, genre: Genre, characters: list[Character]):
    response = auth_client.post(
        "/movies/",
        json={
            "title": "Toy Story 2",
            "release_date": "1999-11-24",
            "rating": 4,
            "genre_id": genre.id,
            "character_ids": [characters[0].id],
        },
    )
    assert response.status_code == 201
    body = response.json()
    assert body["id"] is not None
    assert body["release_date"] == "1999-11-24"
    assert body["genre"] == {"id": genre.id, "name": "Animation"}
    assert [c["name"] for c in body["characters"]] == ["Woody"]


@pytest.mark.parametrize(
    "payload",
    [
        {"rating": 4},  # missing title
        {"title": "X", "rating": 6},  # rating out of range
        {"title": ""},  # empty title
    ],
)
def test_create_movie_invalid(auth_client: TestClient, genre: Genre, payload: dict):
    response = auth_client.post("/movies/", json={"genre_id": genre.id, **payload})
    assert response.status_code == 422


def test_create_movie_unknown_genre(auth_client: TestClient):
    response = auth_client.post("/movies/", json={"title": "X", "genre_id": 999})
    assert response.status_code == 422


def test_create_movie_unknown_character(auth_client: TestClient, genre: Genre):
    response = auth_client.post(
        "/movies/", json={"title": "X", "genre_id": genre.id, "character_ids": [999]}
    )
    assert response.status_code == 422


# update

def test_update_movie(auth_client: TestClient, session: Session, movie: Movie, characters):
    other_genre = Genre(name="Comedy")
    session.add(other_genre)
    session.commit()
    response = auth_client.patch(
        f"/movies/{movie.id}",
        json={
            "title": "Toy Story (Remastered)",
            "genre_id": other_genre.id,
            "character_ids": [characters[1].id],
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["title"] == "Toy Story (Remastered)"
    assert body["rating"] == 5  # unchanged
    assert body["genre"]["name"] == "Comedy"
    assert [c["name"] for c in body["characters"]] == ["Buzz"]


def test_update_movie_not_found(auth_client: TestClient):
    assert auth_client.patch("/movies/999", json={"title": "X"}).status_code == 404


@pytest.mark.parametrize(
    "payload",
    [{"title": None}, {"genre_id": None}, {"rating": 0}, {"genre_id": 999}],
)
def test_update_movie_invalid(auth_client: TestClient, movie: Movie, payload: dict):
    assert auth_client.patch(f"/movies/{movie.id}", json=payload).status_code == 422


# delete

def test_delete_movie(auth_client: TestClient, session: Session, movie: Movie):
    movie_id = movie.id
    response = auth_client.delete(f"/movies/{movie_id}")
    assert response.status_code == 204
    assert auth_client.get(f"/movies/{movie_id}").status_code == 404
    # Link rows are removed, characters themselves are kept.
    assert session.get(CharacterMovieLink, (1, movie_id)) is None
    assert session.get(Character, 1) is not None


def test_delete_movie_not_found(auth_client: TestClient):
    assert auth_client.delete("/movies/999").status_code == 404


# authentication: reads are public, writes need a valid token

def test_list_and_show_movies_are_public(anon_client: TestClient, movie: Movie):
    assert anon_client.get("/movies/").status_code == 200
    assert anon_client.get(f"/movies/{movie.id}").status_code == 200


def test_create_movie_requires_auth(anon_client: TestClient, session: Session, genre: Genre):
    response = anon_client.post("/movies/", json={"title": "Cars", "genre_id": genre.id})
    assert response.status_code == 401
    assert response.headers["www-authenticate"] == "Bearer"
    assert anon_client.get("/movies/").json() == []


def test_update_movie_requires_auth(anon_client: TestClient, movie: Movie):
    response = anon_client.patch(f"/movies/{movie.id}", json={"title": "Changed"})
    assert response.status_code == 401
    assert anon_client.get(f"/movies/{movie.id}").json()["title"] == "Toy Story"


def test_delete_movie_requires_auth(anon_client: TestClient, movie: Movie):
    assert anon_client.delete(f"/movies/{movie.id}").status_code == 401
    assert anon_client.get(f"/movies/{movie.id}").status_code == 200


def test_movie_writes_with_token(
    anon_client: TestClient, auth_headers: dict, genre: Genre, movie: Movie
):
    created = anon_client.post(
        "/movies/", json={"title": "Cars", "genre_id": genre.id}, headers=auth_headers
    )
    assert created.status_code == 201
    updated = anon_client.patch(
        f"/movies/{movie.id}", json={"title": "Changed"}, headers=auth_headers
    )
    assert updated.status_code == 200
    assert anon_client.delete(f"/movies/{movie.id}", headers=auth_headers).status_code == 204
