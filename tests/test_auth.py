from datetime import datetime, timedelta, timezone

import jwt
import pytest
from fastapi.testclient import TestClient

from app.auth import ALGORITHM, SECRET_KEY
from app.models import User


def login(client: TestClient, email: str, password: str):
    return client.post("/auth/token", data={"username": email, "password": password})


# register

def test_register(anon_client: TestClient, session):
    response = anon_client.post(
        "/auth/register", json={"email": "Ariel@Example.com", "password": "under-the-sea"}
    )
    assert response.status_code == 201
    body = response.json()
    assert body["email"] == "ariel@example.com"
    assert "password" not in body and "hashed_password" not in body
    stored = session.get(User, body["id"])
    assert stored.hashed_password != "under-the-sea"


def test_register_duplicate_email(anon_client: TestClient, user: User):
    response = anon_client.post(
        "/auth/register", json={"email": "WALT@example.com", "password": "another-pass"}
    )
    assert response.status_code == 409


@pytest.mark.parametrize(
    "payload",
    [
        {"email": "not-an-email", "password": "long-enough"},
        {"email": "a@example.com", "password": "short"},
        {"email": "a@example.com"},
    ],
)
def test_register_invalid(anon_client: TestClient, payload: dict):
    assert anon_client.post("/auth/register", json=payload).status_code == 422


# login

def test_login(anon_client: TestClient, user: User):
    response = login(anon_client, "walt@example.com", "mickey-mouse")
    assert response.status_code == 200
    body = response.json()
    assert body["token_type"] == "bearer"
    payload = jwt.decode(body["access_token"], SECRET_KEY, algorithms=[ALGORITHM])
    assert payload["sub"] == str(user.id)
    assert "exp" in payload


@pytest.mark.parametrize(
    "email,password",
    [("walt@example.com", "wrong-password"), ("nobody@example.com", "mickey-mouse")],
)
def test_login_bad_credentials(anon_client: TestClient, user: User, email, password):
    assert login(anon_client, email, password).status_code == 401


def test_login_inactive_user(anon_client: TestClient, session, user: User):
    user.is_active = False
    session.add(user)
    session.commit()
    assert login(anon_client, "walt@example.com", "mickey-mouse").status_code == 401


# tokens

def test_register_login_and_write(anon_client: TestClient):
    anon_client.post("/auth/register", json={"email": "belle@example.com", "password": "beauty-beast"})
    token = login(anon_client, "belle@example.com", "beauty-beast").json()["access_token"]
    response = anon_client.post(
        "/genres/", json={"name": "Musical"}, headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 201


def _token(sub: str, minutes: int, key: str = SECRET_KEY) -> str:
    exp = datetime.now(timezone.utc) + timedelta(minutes=minutes)
    return jwt.encode({"sub": sub, "exp": exp}, key, algorithm=ALGORITHM)


@pytest.mark.parametrize(
    "make_token",
    [
        lambda u: _token(str(u.id), -1),  # expired
        lambda u: _token(str(u.id), 30, key="a-different-secret-key-of-32-bytes!"),  # bad signature
        lambda u: _token("999", 30),  # unknown user
        lambda u: "not-a-jwt",
    ],
    ids=["expired", "bad-signature", "unknown-user", "garbage"],
)
def test_invalid_tokens_rejected(anon_client: TestClient, user: User, make_token):
    response = anon_client.post(
        "/genres/", json={"name": "X"}, headers={"Authorization": f"Bearer {make_token(user)}"}
    )
    assert response.status_code == 401
