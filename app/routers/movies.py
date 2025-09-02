from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.service import MovieService
from app.schemas import MovieCreate, MovieUpdate, Movie
from app.database import SessionLocal

router = APIRouter(prefix="/movies", tags=["movies"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[Movie])
def list_movies(db: Session = Depends(get_db)):
    return MovieService(db).list_movies()

@router.get("/{movie_id}", response_model=Movie)
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = MovieService(db).get_movie(movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie

@router.post("/", response_model=Movie)
def create_movie(movie: MovieCreate, db: Session = Depends(get_db)):
    return MovieService(db).add_movie(movie)

@router.put("/{movie_id}", response_model=Movie)
def update_movie(movie_id: int, movie: MovieUpdate, db: Session = Depends(get_db)):
    updated = MovieService(db).update_movie(movie_id, movie)
    if not updated:
        raise HTTPException(status_code=404, detail="Movie not found")
    return updated

@router.delete("/{movie_id}")
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    deleted = MovieService(db).delete_movie(movie_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Movie not found")
    return {"message": "Movie deleted"}
