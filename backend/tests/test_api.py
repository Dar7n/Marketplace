def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_products_empty_by_default(client):
    response = client.get("/products")

    assert response.status_code == 200
    assert response.json() == []


def test_products_can_be_created_and_listed(client):
    product = {
        "title": "Test Product",
        "category": "Tools",
        "price": 1999,
        "rating": 4.5,
        "orders": 3,
        "badge": "New",
        "image": "https://example.com/product.jpg",
    }

    create_response = client.post("/products", json=product)
    list_response = client.get("/products")

    assert create_response.status_code == 201
    created = create_response.json()
    assert created["id"] == 1
    assert {key: created[key] for key in product} == product

    assert list_response.status_code == 200
    assert list_response.json() == [created]


def test_register_login_and_me(client):
    credentials = {"username": "student", "password": "password123"}

    register_response = client.post("/register", json=credentials)
    login_response = client.post("/login", json=credentials)

    assert register_response.status_code == 201
    assert register_response.json() == {"id": 1, "username": "student"}

    assert login_response.status_code == 200
    token = login_response.json()["access_token"]
    assert login_response.json()["token_type"] == "bearer"

    me_response = client.get("/me", headers={"Authorization": f"Bearer {token}"})

    assert me_response.status_code == 200
    assert me_response.json() == {"id": 1, "username": "student"}


def test_register_rejects_duplicate_username(client):
    credentials = {"username": "student", "password": "password123"}

    first_response = client.post("/register", json=credentials)
    second_response = client.post("/register", json=credentials)

    assert first_response.status_code == 201
    assert second_response.status_code == 400
    assert second_response.json()["detail"] == "Username already registered"


def test_login_rejects_invalid_password(client):
    client.post("/register", json={"username": "student", "password": "password123"})

    response = client.post(
        "/login",
        json={"username": "student", "password": "wrong-password"},
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Incorrect username or password"


def test_me_requires_token(client):
    response = client.get("/me")

    assert response.status_code == 401
