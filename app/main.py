from fastapi import FastAPI
from app.routers import movies
from app.database import Base, engine

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Movie API")

app.include_router(movies.router)
