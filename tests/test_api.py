# movie-api/tests/test_api.py
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_and_get_movie():
    response = client.post("/movies/", json={"title": "Matrix", "director": "Wachowski", "year": 1999})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Matrix"

    response = client.get("/movies/")
    assert response.status_code == 200
    assert len(response.json()) >= 1
