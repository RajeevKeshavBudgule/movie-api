# movie-api/tests/test_service.py
from app.schemas import MovieCreate
from app.models import Base, Movie
from app.service import MovieService
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///:memory:")
SessionLocal = sessionmaker(bind=engine)
Base.metadata.create_all(bind=engine)

def test_add_and_list_movies():
    db = SessionLocal()
    service = MovieService(db)

    movie = MovieCreate(title="Inception", director="Nolan", year=2010)
    service.add_movie(movie)

    movies = service.list_movies()
    assert len(movies) == 1
    assert movies[0].title == "Inception"
