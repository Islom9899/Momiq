def test_list_returns_ten_by_default(client):
    response = client.get("/products")
    assert response.status_code ==200
    assert len(response.json())==10

def test_filter_by_species(client):
    cats = client.get("/products",params={"species": "cat"}).json()
    assert len(cats)==5
    assert all(p["species"] == "cat" for p in cats)

def test_limit_cuts_the_list(client):
    items = client.get("/products", params={"limit":3}).json()
    assert [p["id"] for p in items] == [1,2,3]

def test_bad_limit_is_rejected(client):
    assert client.get("/products", params={"limit": 0}).status_code == 422
    assert client.get("/products", params={"limit": 51}).status_code == 422

def test_unknown_species_is_rejected(client):
    assert client.get("/products", params={"species": "bird"}).status_code == 422

def test_get_one_product(client):
    response = client.get("/products/4")
    assert response.status_code == 200
    assert response.json()["name"] == "Chiyillaydigan to'p"

def test_missing_product_is_404(client):
    response = client.get("/products/999")
    assert response.status_code==404
    assert response.json() == {"detail": "Bunday mahsulot topilmadi."}

    