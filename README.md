# Disney API

A REST API for exploring Disney characters, movies and genres, built with [FastAPI](https://fastapi.tiangolo.com/) and [SQLModel](https://sqlmodel.tiangolo.com/) on SQLite.

Anyone can browse the data. Creating, updating or deleting requires an account.

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Getting started

```bash
# 1. Install dependencies
uv sync

# 2. Set the secret used to sign login tokens (required, see .env.example)
export JWT_SECRET_KEY=$(python3 -c "import secrets; print(secrets.token_urlsafe(32))")

# 3. Start the development server
uv run fastapi dev
```

The API runs at http://127.0.0.1:8000. Interactive docs are at http://127.0.0.1:8000/docs.

The SQLite database (`disney.db`) and its tables are created automatically on first start.

### Configuration

| Variable | Required | Default | Description |
| - | - | - | - |
| `JWT_SECRET_KEY` | yes | — | Secret for signing access tokens. The app won't start without it. |
| `ACCESS_TOKEN_MINUTES` | no | `30` | How long an access token stays valid. |

`.env` files aren't loaded automatically: export the variables in your shell.

## Data model

```text
Genre 1 ──── * Movie * ──── * Character
```

- **Genre**: `name` (unique), `image`
- **Movie**: `title`, `image`, `release_date`, `rating` (1–5), and exactly one genre
- **Character**: `name`, `image`, `age`, `weight`, `story`

A movie can have many characters and a character can appear in many movies.

## Authentication

1. Create an account:

   ```bash
   curl -X POST http://127.0.0.1:8000/auth/register \
        -H 'Content-Type: application/json' \
        -d '{"email": "you@example.com", "password": "at-least-8-chars"}'
   ```

2. Log in to get an access token (the `username` field holds your email):

   ```bash
   curl -X POST http://127.0.0.1:8000/auth/token \
        -d 'username=you@example.com&password=at-least-8-chars'
   ```

3. Send the token on write requests:

   ```bash
   curl -X POST http://127.0.0.1:8000/genres/ \
        -H 'Authorization: Bearer <access_token>' \
        -H 'Content-Type: application/json' \
        -d '{"name": "Animation"}'
   ```

In the interactive docs, click **Authorize** and enter your email and password.

## Endpoints

| Method | Path | Auth | Description |
| - | - | - | - |
| `POST` | `/auth/register` | — | Create an account |
| `POST` | `/auth/token` | — | Log in, returns a bearer token |
| `GET` | `/movies/` | — | List movies |
| `GET` | `/movies/{id}` | — | Get a movie |
| `POST` | `/movies/` | required | Create a movie |
| `PATCH` | `/movies/{id}` | required | Update a movie |
| `DELETE` | `/movies/{id}` | required | Delete a movie |

`/characters/` and `/genres/` have the same five operations with the same access rules.

Relations are set by id:

- A movie takes `genre_id` and `character_ids`.
- A character takes `movie_ids`.
- On update, sending `character_ids` or `movie_ids` replaces the whole list.

### Status codes

| Code | When |
| - | - |
| `201` | Created |
| `204` | Deleted |
| `401` | Missing, invalid or expired token on a write request |
| `404` | The item doesn't exist |
| `409` | Duplicate genre name or email, or deleting a genre that still has movies |
| `422` | Invalid data, or a `genre_id` / `character_ids` / `movie_ids` that doesn't exist |

## Tests

```bash
uv run pytest                                        # all tests
uv run pytest tests/test_movies.py                   # one file
uv run pytest tests/test_movies.py::test_create_movie  # one test
```

Tests use an in-memory database and never touch `disney.db`.

## Project structure

```text
app/
  main.py       # FastAPI app, registers the routers
  database.py   # SQLite engine and session dependency
  models.py     # Database tables
  auth.py       # Password hashing, JWT tokens, get_current_user
  schemas/      # Request and response schemas
  routers/      # Endpoints: auth, movies, characters, genres
tests/          # pytest suite
```

## Notes

- There are no database migrations. After changing a model, delete `disney.db` and restart to recreate the tables.
- Sign-up is public, so any registered user can edit or delete any record.
