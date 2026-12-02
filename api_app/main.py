from typing import Any, Dict, List
from fastapi import Depends, FastAPI
from sqlalchemy import select
from sqlalchemy.orm import Session
from api_app.database import Base, engine, get_db
from api_app.models import Link, Movie, Rating, Tag

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def read_root() -> Dict[str, str]:
    return {"hello": "world"}


@app.get("/movies")
def get_movies(
    limit: int = 100, db: Session = Depends(get_db)
) -> List[Dict[str, Any]]:
    stmt = select(Movie)
    if limit > 0:
        stmt = stmt.limit(limit)
    movies = db.scalars(stmt).all()
    return [
        {
            "movieId": m.movieId,
            "title": m.title,
            "genres": m.genres,
        }
        for m in movies
    ]


@app.get("/links")
def get_links(
    limit: int = 100, db: Session = Depends(get_db)
) -> List[Dict[str, Any]]:
    stmt = select(Link)
    if limit > 0:
        stmt = stmt.limit(limit)
    links = db.scalars(stmt).all()
    return [
        {
            "movieId": link.movieId,
            "imdbId": link.imdbId,
            "tmdbId": link.tmdbId,
        }
        for link in links
    ]


@app.get("/ratings")
def get_ratings(
    limit: int = 100, db: Session = Depends(get_db)
) -> List[Dict[str, Any]]:
    stmt = select(Rating)
    if limit > 0:
        stmt = stmt.limit(limit)
    ratings = db.scalars(stmt).all()
    return [
        {
            "userId": r.userId,
            "movieId": r.movieId,
            "rating": r.rating,
            "timestamp": r.timestamp,
        }
        for r in ratings
    ]


@app.get("/tags")
def get_tags(
    limit: int = 100, db: Session = Depends(get_db)
) -> List[Dict[str, Any]]:
    stmt = select(Tag)
    if limit > 0:
        stmt = stmt.limit(limit)
    tags = db.scalars(stmt).all()
    return [
        {
            "userId": t.userId,
            "movieId": t.movieId,
            "tag": t.tag,
            "timestamp": t.timestamp,
        }
        for t in tags
    ]
