import csv
from pathlib import Path
from sqlalchemy import select
from database import Base, SessionLocal, engine
from models import Movie, Link, Rating, Tag

BASE_DIR = Path(__file__).resolve().parent
CSV_DIR = BASE_DIR / "csv_files"


def init_db():
    Base.metadata.create_all(engine)

    with SessionLocal() as session:
        if session.scalar(select(Movie).limit(1)) is not None:
            return

        with open(CSV_DIR / "movies.csv", "r", encoding="utf-8", newline="") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                id, title, description = row
                session.add(Movie(id=int(id), title=title, description=description))

        session.commit()

        with open(CSV_DIR / "links.csv", "r", encoding="utf-8", newline="") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                movieId, imdbId, tmdbId = row
                session.add(
                    Link(
                        movieId=int(movieId),
                        imdbId=imdbId,
                        tmdbId=int(tmdbId) if tmdbId else None,
                    )
                )

        with open(CSV_DIR / "ratings.csv", "r", encoding="utf-8", newline="") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                userId, movieId, rating, timestamp = row
                session.add(
                    Rating(
                        userId=int(userId),
                        movieId=int(movieId),
                        rating=float(rating),
                        timestamp=int(timestamp),
                    )
                )

        with open(CSV_DIR / "tags.csv", "r", encoding="utf-8", newline="") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                userId, movieId, tag, timestamp = row
                session.add(
                    Tag(
                        userId=int(userId),
                        movieId=int(movieId),
                        tag=tag,
                        timestamp=int(timestamp),
                    )
                )

        session.commit()
