import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.models import Character, CharacterMovieLink, Genre, Movie


@pytest.fixture
def movies(session: Session) -> list[Movie]:
    genre = Genre(name="Animation")
    items = [Movie(title="Toy Story", genre=genre), Movie(title="Toy Story 2", genre=genre)]
    session.add_all(items)
    session.commit()
    for m in items:
        session.refresh(m)
    return items


@pytest.fixture
def character(session: Session, movies: list[Movie]) -> Character:
    character = Character(name="Woody", age=40, weight=1.5, story="A cowboy doll", movies=movies)
    session.add(character)
    session.commit()
    session.refresh(character)
    return character


# list

def test_list_characters_empty(auth_client: TestClient):
    response = auth_client.get("/characters/")
    assert response.status_code == 200
    assert response.json() == []


def test_list_characters(auth_client: TestClient, character: Character):
    response = auth_client.get("/characters/")
    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert body[0]["name"] == "Woody"
    assert {m["title"] for m in body[0]["movies"]} == {"Toy Story", "Toy Story 2"}


# show

def test_show_character(auth_client: TestClient, character: Character):
    response = auth_client.get(f"/characters/{character.id}")
    assert response.status_code == 200
    body = response.json()
    assert body["id"] == character.id
    assert body["story"] == "A cowboy doll"


def test_show_character_not_found(auth_client: TestClient):
    assert auth_client.get("/characters/999").status_code == 404


# create

def test_create_character(auth_client: TestClient, movies: list[Movie]):
    response = auth_client.post(
        "/characters/",
        json={"name": "Buzz", "age": 30, "weight": 2.0, "movie_ids": [movies[0].id]},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["id"] is not None
    assert body["name"] == "Buzz"
    assert body["movies"] == [{"id": movies[0].id, "title": "Toy Story"}]


def test_create_character_without_movies(auth_client: TestClient):
    response = auth_client.post("/characters/", json={"name": "Rex"})
    assert response.status_code == 201
    assert response.json()["movies"] == []


@pytest.mark.parametrize(
    "payload",
    [
        {"age": 3},  # missing name
        {"name": ""},  # empty name
        {"name": "X", "age": -1},
        {"name": "X", "weight": 0},
        {"name": "X", "movie_ids": [999]},  # unknown movie
    ],
)
def test_create_character_invalid(auth_client: TestClient, payload: dict):
    assert auth_client.post("/characters/", json=payload).status_code == 422


# update

def test_update_character(auth_client: TestClient, character: Character, movies: list[Movie]):
    response = auth_client.patch(
        f"/characters/{character.id}",
        json={"name": "Sheriff Woody", "movie_ids": [movies[1].id]},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["name"] == "Sheriff Woody"
    assert body["age"] == 40  # unchanged
    assert [m["title"] for m in body["movies"]] == ["Toy Story 2"]


def test_update_character_not_found(auth_client: TestClient):
    assert auth_client.patch("/characters/999", json={"name": "X"}).status_code == 404


@pytest.mark.parametrize(
    "payload",
    [{"name": None}, {"movie_ids": None}, {"age": -5}, {"movie_ids": [999]}],
)
def test_update_character_invalid(auth_client: TestClient, character: Character, payload: dict):
    assert auth_client.patch(f"/characters/{character.id}", json=payload).status_code == 422


# delete

def test_delete_character(
    auth_client: TestClient, session: Session, character: Character, movies: list[Movie]
):
    character_id = character.id
    response = auth_client.delete(f"/characters/{character_id}")
    assert response.status_code == 204
    assert auth_client.get(f"/characters/{character_id}").status_code == 404
    # Link rows are removed, movies themselves are kept.
    assert session.get(CharacterMovieLink, (character_id, movies[0].id)) is None
    assert session.get(Movie, movies[0].id) is not None


def test_delete_character_not_found(auth_client: TestClient):
    assert auth_client.delete("/characters/999").status_code == 404


# authentication: reads are public, writes need a valid token

def test_list_and_show_characters_are_public(anon_client: TestClient, character: Character):
    assert anon_client.get("/characters/").status_code == 200
    assert anon_client.get(f"/characters/{character.id}").status_code == 200


def test_create_character_requires_auth(anon_client: TestClient):
    response = anon_client.post("/characters/", json={"name": "Buzz"})
    assert response.status_code == 401
    assert response.headers["www-authenticate"] == "Bearer"
    assert anon_client.get("/characters/").json() == []


def test_update_character_requires_auth(anon_client: TestClient, character: Character):
    response = anon_client.patch(f"/characters/{character.id}", json={"name": "Changed"})
    assert response.status_code == 401
    assert anon_client.get(f"/characters/{character.id}").json()["name"] == "Woody"


def test_delete_character_requires_auth(anon_client: TestClient, character: Character):
    assert anon_client.delete(f"/characters/{character.id}").status_code == 401
    assert anon_client.get(f"/characters/{character.id}").status_code == 200


def test_character_writes_with_token(
    anon_client: TestClient, auth_headers: dict, character: Character
):
    created = anon_client.post("/characters/", json={"name": "Buzz"}, headers=auth_headers)
    assert created.status_code == 201
    updated = anon_client.patch(
        f"/characters/{character.id}", json={"name": "Changed"}, headers=auth_headers
    )
    assert updated.status_code == 200
    assert (
        anon_client.delete(f"/characters/{character.id}", headers=auth_headers).status_code
        == 204
    )
