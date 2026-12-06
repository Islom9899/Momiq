import pytest
from fastapi.testclient import TestClient

from app import data
from app.main import app


@pytest.fixture
def client():
    """Har bir test toza "baza" bilan boshlanadi."""
    data.PETS.clear()
    return TestClient(app)

@pytest.fixture
def rex(client):
    """Tayyor hayvon: 6 oylik kuchukcha Rex."""
    response = client.post("/pets", json={"name":"Rex", "species": "dog","age_years":0.5, "weight_kg":6.2})
    return response.json()
