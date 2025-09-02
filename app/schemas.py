from pydantic import BaseModel, Field

class MovieBase(BaseModel):
    title: str
    director: str
    year: int
    genre: str
    rating: float = Field(..., ge=1, le=10)

class MovieCreate(MovieBase):
    pass

class MovieUpdate(MovieBase):
    pass

class Movie(MovieBase):
    id: int

    class Config:
        from_attributes = True  # v2 fix
