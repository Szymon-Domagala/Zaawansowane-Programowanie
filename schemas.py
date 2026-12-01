from pydantic import BaseModel, ConfigDict


class MovieOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str


class LinkOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    movieId: int
    imdbId: str
    tmdbId: int | None


class RatingOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    userId: int
    movieId: int
    rating: float
    timestamp: int


class TagOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    userId: int
    movieId: int
    tag: str
    timestamp: int
