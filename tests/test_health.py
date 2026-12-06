def test_root_says_welcom(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Momiq APIga xush kelibsiz!"}

def test_health_is_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    
