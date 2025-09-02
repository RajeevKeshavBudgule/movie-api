from sqlalchemy.orm import Session
from app import models, schemas

class MovieDAO:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Movie).all()

    def get_by_id(self, movie_id: int):
        return self.db.query(models.Movie).filter(models.Movie.id == movie_id).first()

    def create(self, movie: schemas.MovieCreate):
        db_movie = models.Movie(**movie.dict())
        self.db.add(db_movie)
        self.db.commit()
        self.db.refresh(db_movie)
        return db_movie

    def update(self, movie_id: int, movie: schemas.MovieUpdate):
        db_movie = self.get_by_id(movie_id)
        if db_movie:
            for key, value in movie.dict().items():
                setattr(db_movie, key, value)
            self.db.commit()
            self.db.refresh(db_movie)
        return db_movie

    def delete(self, movie_id: int):
        db_movie = self.get_by_id(movie_id)
        if db_movie:
            self.db.delete(db_movie)
            self.db.commit()
        return db_movie

