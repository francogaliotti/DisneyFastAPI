import os

# Must be set before app.auth is imported.
os.environ.setdefault("JWT_SECRET_KEY", "test-secret-key-not-for-production")

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlmodel import Session, SQLModel, create_engine  # noqa: E402
from sqlmodel.pool import StaticPool  # noqa: E402

from app.auth import get_current_user, hash_password  # noqa: E402
from app.database import get_session  # noqa: E402
from app.main import app  # noqa: E402
from app.models import User  # noqa: E402


@pytest.fixture
def session():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session


@pytest.fixture
def user(session: Session) -> User:
    user = User(email="walt@example.com", hashed_password=hash_password("mickey-mouse"))
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


@pytest.fixture
def anon_client(session: Session):
    """Client with no credentials: real auth checks apply."""
    app.dependency_overrides[get_session] = lambda: session
    # Not used as a context manager, so the lifespan (which creates disney.db) doesn't run.
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def auth_client(anon_client: TestClient, user: User):
    """Client acting as a logged-in user. Bypasses token checks by overriding
    get_current_user, for testing CRUD logic. Use anon_client + auth_headers to
    test authentication itself."""
    app.dependency_overrides[get_current_user] = lambda: user
    return anon_client


@pytest.fixture
def auth_headers(anon_client: TestClient, user: User) -> dict[str, str]:
    """Authorization header with a real token obtained from POST /auth/token."""
    response = anon_client.post(
        "/auth/token", data={"username": "walt@example.com", "password": "mickey-mouse"}
    )
    assert response.status_code == 200
    return {"Authorization": f"Bearer {response.json()['access_token']}"}
