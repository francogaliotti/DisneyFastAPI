import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.models import Genre, Movie


@pytest.fixture
def genre(session: Session) -> Genre:
    genre = Genre(name="Animation", image="animation.png")
    session.add(genre)
    session.commit()
    session.refresh(genre)
    return genre


@pytest.fixture
def movie(session: Session, genre: Genre) -> Movie:
    movie = Movie(title="Toy Story", genre=genre)
    session.add(movie)
    session.commit()
    session.refresh(movie)
    return movie


# list

def test_list_genres_empty(auth_client: TestClient):
    response = auth_client.get("/genres/")
    assert response.status_code == 200
    assert response.json() == []


def test_list_genres(auth_client: TestClient, movie: Movie):
    response = auth_client.get("/genres/")
    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert body[0]["name"] == "Animation"
    assert body[0]["movies"] == [{"id": movie.id, "title": "Toy Story"}]


# show

def test_show_genre(auth_client: TestClient, genre: Genre):
    response = auth_client.get(f"/genres/{genre.id}")
    assert response.status_code == 200
    assert response.json() == {
        "id": genre.id,
        "name": "Animation",
        "image": "animation.png",
        "movies": [],
    }


def test_show_genre_not_found(auth_client: TestClient):
    assert auth_client.get("/genres/999").status_code == 404


# create

def test_create_genre(auth_client: TestClient):
    response = auth_client.post("/genres/", json={"name": "Comedy"})
    assert response.status_code == 201
    body = response.json()
    assert body["id"] is not None
    assert body["name"] == "Comedy"
    assert body["image"] is None
    assert body["movies"] == []


@pytest.mark.parametrize("payload", [{}, {"name": ""}, {"image": "x.png"}])
def test_create_genre_invalid(auth_client: TestClient, payload: dict):
    assert auth_client.post("/genres/", json=payload).status_code == 422


def test_create_genre_duplicate_name(auth_client: TestClient, genre: Genre):
    assert auth_client.post("/genres/", json={"name": "Animation"}).status_code == 409


# update

def test_update_genre(auth_client: TestClient, genre: Genre):
    response = auth_client.patch(f"/genres/{genre.id}", json={"name": "Animated"})
    assert response.status_code == 200
    body = response.json()
    assert body["name"] == "Animated"
    assert body["image"] == "animation.png"  # unchanged


def test_update_genre_same_name(auth_client: TestClient, genre: Genre):
    response = auth_client.patch(f"/genres/{genre.id}", json={"name": "Animation"})
    assert response.status_code == 200


def test_update_genre_not_found(auth_client: TestClient):
    assert auth_client.patch("/genres/999", json={"name": "X"}).status_code == 404


@pytest.mark.parametrize("payload", [{"name": None}, {"name": ""}])
def test_update_genre_invalid(auth_client: TestClient, genre: Genre, payload: dict):
    assert auth_client.patch(f"/genres/{genre.id}", json=payload).status_code == 422


def test_update_genre_duplicate_name(auth_client: TestClient, session: Session, genre: Genre):
    session.add(Genre(name="Comedy"))
    session.commit()
    response = auth_client.patch(f"/genres/{genre.id}", json={"name": "Comedy"})
    assert response.status_code == 409


# delete

def test_delete_genre(auth_client: TestClient, genre: Genre):
    genre_id = genre.id
    assert auth_client.delete(f"/genres/{genre_id}").status_code == 204
    assert auth_client.get(f"/genres/{genre_id}").status_code == 404


def test_delete_genre_in_use(auth_client: TestClient, genre: Genre, movie: Movie):
    response = auth_client.delete(f"/genres/{genre.id}")
    assert response.status_code == 409
    assert auth_client.get(f"/genres/{genre.id}").status_code == 200


def test_delete_genre_not_found(auth_client: TestClient):
    assert auth_client.delete("/genres/999").status_code == 404


# authentication: reads are public, writes need a valid token

def test_list_and_show_genres_are_public(anon_client: TestClient, genre: Genre):
    assert anon_client.get("/genres/").status_code == 200
    assert anon_client.get(f"/genres/{genre.id}").status_code == 200


def test_create_genre_requires_auth(anon_client: TestClient):
    response = anon_client.post("/genres/", json={"name": "Comedy"})
    assert response.status_code == 401
    assert response.headers["www-authenticate"] == "Bearer"
    assert anon_client.get("/genres/").json() == []


def test_update_genre_requires_auth(anon_client: TestClient, genre: Genre):
    response = anon_client.patch(f"/genres/{genre.id}", json={"name": "Changed"})
    assert response.status_code == 401
    assert anon_client.get(f"/genres/{genre.id}").json()["name"] == "Animation"


def test_delete_genre_requires_auth(anon_client: TestClient, genre: Genre):
    assert anon_client.delete(f"/genres/{genre.id}").status_code == 401
    assert anon_client.get(f"/genres/{genre.id}").status_code == 200


def test_genre_writes_with_token(anon_client: TestClient, auth_headers: dict, genre: Genre):
    created = anon_client.post("/genres/", json={"name": "Comedy"}, headers=auth_headers)
    assert created.status_code == 201
    updated = anon_client.patch(
        f"/genres/{genre.id}", json={"name": "Changed"}, headers=auth_headers
    )
    assert updated.status_code == 200
    assert anon_client.delete(f"/genres/{genre.id}", headers=auth_headers).status_code == 204
