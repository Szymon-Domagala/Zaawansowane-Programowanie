from contextlib import asynccontextmanager
from models import Movie, Tag, Link, Rating
from database import SessionLocal
from import_data import init_db
from schemas import MovieOut, TagOut, LinkOut, RatingOut
from fastapi import FastAPI
from sqlalchemy import select


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/movies", response_model=list[MovieOut])
def read_movies():
    with SessionLocal() as session:
        stmt = select(Movie)
        return session.scalars(stmt).all()


@app.get("/tags", response_model=list[TagOut])
def read_tags():
    with SessionLocal() as session:
        stmt = select(Tag)
        return session.scalars(stmt).all()


@app.get("/links", response_model=list[LinkOut])
def read_links():
    with SessionLocal() as session:
        stmt = select(Link)
        return session.scalars(stmt).all()


@app.get("/ratings", response_model=list[RatingOut])
def read_ratings():
    with SessionLocal() as session:
        stmt = select(Rating)
        return session.scalars(stmt).all()
