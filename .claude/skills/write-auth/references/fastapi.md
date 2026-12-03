# FastAPI patterns

Use these only if the project has no authentication of its own.
Stack: OAuth2 password flow + JWT (PyJWT) + password hashing (pwdlib).
If the project already uses other libraries (e.g. passlib, python-jose,
fastapi-users), use those instead.

Install: `uv add pyjwt "pwdlib[argon2]" python-multipart`
(`python-multipart` is needed for the login form).

## File layout

```text
app/
  models/user.py       # User model (only if it doesn't exist)
  auth.py              # hashing, tokens, get_current_user dependency
  routers/auth.py      # POST /auth/token (login)
```

## User model (only if missing)

```python
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    is_active: Mapped[bool] = mapped_column(default=True)
```

Create the Alembic migration for it.

## app/auth.py

```python
import os
from datetime import datetime, timedelta, timezone

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models.user import User

SECRET_KEY = os.environ["JWT_SECRET_KEY"]
ALGORITHM = "HS256"
ACCESS_TOKEN_MINUTES = int(os.getenv("ACCESS_TOKEN_MINUTES", "30"))

password_hash = PasswordHash.recommended()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(password: str, hashed: str) -> bool:
    return password_hash.verify(password, hashed)


def create_access_token(user_id: int) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_MINUTES)
    return jwt.encode({"sub": str(user_id), "exp": expire}, SECRET_KEY, algorithm=ALGORITHM)


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    unauthorized = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = int(payload["sub"])
    except (jwt.InvalidTokenError, KeyError, ValueError):
        raise unauthorized
    user = db.get(User, user_id)
    if user is None or not user.is_active:
        raise unauthorized
    return user
```

## app/routers/auth.py

```python
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/token")
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.scalars(select(User).where(User.email == form.username)).first()
    if user is None or not verify_password(form.password, user.hashed_password):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Incorrect email or password")
    return {"access_token": create_access_token(user.id), "token_type": "bearer"}
```

Register it in `main.py`: `app.include_router(auth.router)`.

## Protecting write endpoints

Add the dependency **only** to POST, PUT/PATCH and DELETE endpoints.
Leave GET endpoints untouched.

```python
from app.auth import get_current_user

@router.get("/", response_model=list[BookRead])                 # public
def list_books(db: Session = Depends(get_db)): ...

@router.post("/", response_model=BookRead, status_code=201,
             dependencies=[Depends(get_current_user)])          # protected
def create_book(data: BookCreate, db: Session = Depends(get_db)): ...
```

If the endpoint needs the user (e.g. to set an owner), use a parameter
instead: `current_user: User = Depends(get_current_user)`.

## Detecting existing protection

An endpoint is already protected if it has `Depends(get_current_user)` (or a
similar dependency using `OAuth2PasswordBearer`, `HTTPBearer`, `Security(...)`)
in its parameters, its decorator's `dependencies=[...]`, or its router's
`APIRouter(dependencies=[...])`.

## Creating the first user (no public sign-up)

Add a small script `scripts/create_user.py` that asks for email and password
and saves the user with `hash_password(...)`.

## Tests

Override `get_current_user` with `app.dependency_overrides` for the
authenticated cases, and send no `Authorization` header for the anonymous
ones (expect 401).
