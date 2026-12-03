from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import models  # noqa: F401  (registers the tables on SQLModel.metadata)
from app.database import create_db_and_tables
from app.routers import auth, characters, genres, movies


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(title="Disney API", lifespan=lifespan)

app.include_router(auth.router)
app.include_router(movies.router)
app.include_router(characters.router)
app.include_router(genres.router)
