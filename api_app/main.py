import csv
import os
from typing import Any, Dict, List
from fastapi import FastAPI
from api_app.models import Link, Movie, Rating, Tag

app = FastAPI()

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")


@app.get("/")
def read_root() -> Dict[str, str]:
    return {"hello": "world"}


@app.get("/movies")
def get_movies(limit: int = 100) -> List[Dict[str, Any]]:
    file_path = os.path.join(DATA_DIR, "movies.csv")
    movies_list: List[Dict[str, Any]] = []
    with open(file_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for index, row in enumerate(reader):
            if limit > 0 and index >= limit:
                break
            movie = Movie(
                movie_id=int(row["movieId"]),
                title=row["title"],
                genres=row["genres"],
            )
            movies_list.append(movie.__dict__)
    return movies_list


@app.get("/links")
def get_links(limit: int = 100) -> List[Dict[str, Any]]:
    file_path = os.path.join(DATA_DIR, "links.csv")
    links_list: List[Dict[str, Any]] = []
    with open(file_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for index, row in enumerate(reader):
            if limit > 0 and index >= limit:
                break
            link = Link(
                movie_id=int(row["movieId"]),
                imdb_id=row["imdbId"],
                tmdb_id=row["tmdbId"],
            )
            links_list.append(link.__dict__)
    return links_list


@app.get("/ratings")
def get_ratings(limit: int = 100) -> List[Dict[str, Any]]:
    file_path = os.path.join(DATA_DIR, "ratings.csv")
    ratings_list: List[Dict[str, Any]] = []
    with open(file_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for index, row in enumerate(reader):
            if limit > 0 and index >= limit:
                break
            rating = Rating(
                user_id=int(row["userId"]),
                movie_id=int(row["movieId"]),
                rating=float(row["rating"]),
                timestamp=int(row["timestamp"]),
            )
            ratings_list.append(rating.__dict__)
    return ratings_list


@app.get("/tags")
def get_tags(limit: int = 100) -> List[Dict[str, Any]]:
    file_path = os.path.join(DATA_DIR, "tags.csv")
    tags_list: List[Dict[str, Any]] = []
    with open(file_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for index, row in enumerate(reader):
            if limit > 0 and index >= limit:
                break
            tag = Tag(
                user_id=int(row["userId"]),
                movie_id=int(row["movieId"]),
                tag=row["tag"],
                timestamp=int(row["timestamp"]),
            )
            tags_list.append(tag.__dict__)
    return tags_list
