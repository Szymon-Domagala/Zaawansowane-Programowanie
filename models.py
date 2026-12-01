from sqlalchemy import ForeignKey, create_engine, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from database import Base


class Movie(Base):
    __tablename__ = "movies"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(String(200))

    links: Mapped["Link | None"] = relationship(
        back_populates="movie", cascade="all, delete-orphan"
    )
    ratings: Mapped[list["Rating"]] = relationship(
        back_populates="movie", cascade="all, delete-orphan"
    )
    tags: Mapped[list["Tag"]] = relationship(
        back_populates="movie", cascade="all, delete-orphan"
    )


class Link(Base):
    __tablename__ = "links"

    movieId: Mapped[int] = mapped_column(ForeignKey("movies.id"), primary_key=True)
    imdbId: Mapped[str] = mapped_column(String(100))
    tmdbId: Mapped[int | None]

    movie: Mapped["Movie"] = relationship(back_populates="links")


class Rating(Base):
    __tablename__ = "ratings"

    userId: Mapped[int] = mapped_column(primary_key=True)
    movieId: Mapped[int] = mapped_column(ForeignKey("movies.id"), primary_key=True)
    rating: Mapped[float]
    timestamp: Mapped[int]

    movie: Mapped["Movie"] = relationship(back_populates="ratings")


class Tag(Base):
    __tablename__ = "tags"

    id: Mapped[int] = mapped_column(primary_key=True)
    userId: Mapped[int]
    movieId: Mapped[int] = mapped_column(ForeignKey("movies.id"))
    tag: Mapped[str] = mapped_column(String(100))
    timestamp: Mapped[int]

    movie: Mapped["Movie"] = relationship(back_populates="tags")
