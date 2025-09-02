from sqlalchemy.orm import Session
from app.dao import MovieDAO
from app import schemas

class MovieService:
    def __init__(self, db: Session):
        self.dao = MovieDAO(db)

    def list_movies(self):
        return self.dao.get_all()

    def get_movie(self, movie_id: int):
        return self.dao.get_by_id(movie_id)

    def add_movie(self, movie: schemas.MovieCreate):
        return self.dao.create(movie)

    def update_movie(self, movie_id: int, movie: schemas.MovieUpdate):
        return self.dao.update(movie_id, movie)

    def delete_movie(self, movie_id: int):
        return self.dao.delete(movie_id)
