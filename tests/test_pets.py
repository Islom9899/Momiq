def test_creat_pet(client):
    response = client.post("/pets", json={"name": "Mosh", "species":"cat","age_years":3,"weight_kg": 4.1},)
    assert response.status_code==201
    assert response.json() == {
        "name": "Mosh",
        "species": "cat",
        "age_years":3.0,
        "weight_kg": 4.1,
        "id": 1,
    }

def test_ids_grow_one_by_one(client):
    first = client.post("/pets", json = {"name": "Rex", "species": "dog", "age_years":0.5, "weight_kg":6.2},).json()
    second = client.post("/pets", json = {"name": "Mosh", "species": "cat", "age_years":3, "weight_kg":4.1},).json()
    assert (first["id"], second["id"]) ==(1,2)

def test_get_pet(client, rex):
    response = client.get(f"/pets/{rex['id']}")
    assert response.status_code == 200
    assert response.json()["name"] == "Rex"

def test_missing_pet_is_404(client):
    response = client.get("/pets/42")
    assert response.status_code == 404
    assert response.json() == {"detail": "Bunday hayvon topilmadi"}

def test_invalid_pet_is_rejected(client):
    response = client.post("/pets",json={"name": "","species": "fish","age_years": -1,"weight_kg": 6.2},)
    assert response.status_code==422
    broken_fields = [error["loc"][-1] for error in response.json()["detail"]]
    assert broken_fields == ["name","species","age_years"]

def test_recommendations_for_puppy(client, rex):
    response = client.get(f"/pets/{rex['id']}/recommendations")
    assert response.status_code == 200
    items = response.json()
    assert [item["product"]["id"] for item in items] == [4, 1, 5, 7, 6]
    assert items[1]["reason"] == "Rexning yoshiga mos"

def test_recommendations_respect_k(client, rex):
    items = client.get(f"/pets/{rex['id']}/recommendations", params={"k": 2}).json()
    assert len(items) == 2

def test_recommendations_for_missing_pet(client):
    assert client.get("/pets/42/recommendations").status_code == 404
