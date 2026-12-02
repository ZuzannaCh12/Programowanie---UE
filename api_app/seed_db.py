import csv
import os
from api_app.database import Base, SessionLocal, engine
from api_app.models import Link, Movie, Rating, Tag

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def seed_database() -> None:
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    with SessionLocal() as db:
        movies_path = os.path.join(DATA_DIR, "movies.csv")
        with open(movies_path, mode="r", encoding="utf-8") as f:
            movies = [
                Movie(
                    movieId=int(row["movieId"]),
                    title=row["title"],
                    genres=row["genres"],
                )
                for row in csv.DictReader(f)
            ]
        db.bulk_save_objects(movies)
        print(f"Załadowano {len(movies)} filmów.")

        links_path = os.path.join(DATA_DIR, "links.csv")
        with open(links_path, mode="r", encoding="utf-8") as f:
            links = [
                Link(
                    movieId=int(row["movieId"]),
                    imdbId=row["imdbId"],
                    tmdbId=row["tmdbId"],
                )
                for row in csv.DictReader(f)
            ]
        db.bulk_save_objects(links)
        print(f"Załadowano {len(links)} linków.")

        ratings_path = os.path.join(DATA_DIR, "ratings.csv")
        with open(ratings_path, mode="r", encoding="utf-8") as f:
            ratings = [
                Rating(
                    userId=int(row["userId"]),
                    movieId=int(row["movieId"]),
                    rating=float(row["rating"]),
                    timestamp=int(row["timestamp"]),
                )
                for row in csv.DictReader(f)
            ]
        db.bulk_save_objects(ratings)
        print(f"Załadowano {len(ratings)} ocen.")

        tags_path = os.path.join(DATA_DIR, "tags.csv")
        with open(tags_path, mode="r", encoding="utf-8") as f:
            tags = [
                Tag(
                    userId=int(row["userId"]),
                    movieId=int(row["movieId"]),
                    tag=row["tag"],
                    timestamp=int(row["timestamp"]),
                )
                for row in csv.DictReader(f)
            ]
        db.bulk_save_objects(tags)
        print(f"Załadowano {len(tags)} tagów.")

        db.commit()
    print("Baza danych SQLite (movies.db) została pomyślnie zasilona!")


if __name__ == "__main__":
    seed_database()
