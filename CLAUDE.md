# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Backend-only FastAPI app modelling Disney characters, movies and genres, persisted with SQLModel on SQLite.

## Commands

Dependencies are managed with `uv` (Python >= 3.12).

- Install/sync deps: `uv sync`
- Add a dependency: `uv add <pkg>`
- Run dev server (auto-reload, docs at http://127.0.0.1:8000/docs): `uv run fastapi dev`
- Run production server: `uv run fastapi run`

`JWT_SECRET_KEY` must be set in the environment or the app fails at import (see `.env.example`; nothing loads `.env` automatically). Tests set a dummy value in `tests/conftest.py`.

`fastapi dev`/`run` need no path argument: `[tool.fastapi] entrypoint = "app.main:app"` in `pyproject.toml` points at the app.

- Run tests: `uv run pytest`; single test: `uv run pytest tests/test_movies.py::test_create_movie`

No linter is configured. Tests use an in-memory SQLite DB via `app.dependency_overrides[get_session]` (see `tests/conftest.py`) and never touch `disney.db`. Fixtures: `auth_client` bypasses token checks (overrides `get_current_user`) and is for CRUD logic; `anon_client` sends no credentials; `auth_headers` holds a real token from `POST /auth/token`. Each resource's test file ends with an authentication section (anonymous reads 200, anonymous writes 401, writes with `auth_headers` succeed). Ad-hoc scripts that import `app.*` must be run from the project root with `PYTHONPATH=.` (the project is not installed as a package).

## Architecture

- `app/models.py` — SQLModel table classes. `Genre` 1—N `Movie` (`Movie.genre_id` is a required FK, so every movie has exactly one genre). `Character` N—M `Movie` through the `CharacterMovieLink` association table (composite PK of both FKs); both sides use `Relationship(..., link_model=CharacterMovieLink)` with `back_populates`.
- `app/database.py` — single module-level `engine` for `sqlite:///disney.db` (relative to the working directory, created on first startup; `check_same_thread=False` for FastAPI's threadpool), `create_db_and_tables()`, and a `get_session()` generator intended for use as a `Depends` dependency in future endpoints.
- `app/schemas/` holds request/response schemas (non-table SQLModel classes) and `app/routers/` one `APIRouter` per resource, registered in `app/main.py`. Table models in `app/models.py` don't validate input (SQLModel `table=True` classes skip validation), so constraints like `rating` 1–5 must live in the schemas. Relations are written by id (`genre_id`, `character_ids`, `movie_ids`); routers check that referenced rows exist and return 422 otherwise, since SQLite doesn't enforce foreign keys by default. Conflicts with existing data (duplicate `Genre.name`, deleting a genre that still has movies) return 409.
- Auth: `app/auth.py` (argon2 hashing via pwdlib, JWT via PyJWT, `get_current_user` dependency) and `app/routers/auth.py` (`POST /auth/register`, `POST /auth/token` — OAuth2 password form, `username` holds the email). Reads (list/show) are public; each write endpoint opts in with `dependencies=require_user` on its decorator rather than a router-wide dependency, so new routers must do the same.
- `app/main.py` — creates the `FastAPI` app and calls `create_db_and_tables()` in a `lifespan` handler. It imports `app.models` purely for its side effect of registering tables on `SQLModel.metadata`; keep that import (or import models elsewhere before startup) or tables won't be created.

There are no migrations: tables are created with `create_all`, which does not alter existing tables. After changing a model, delete `disney.db` to recreate the schema.

`docs/fast-api.md` is a collection of FastAPI documentation snippets used as reference for this project.
