def test_read_root(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "FastAPI 小型项目已启动"}


def test_create_and_list_users(client):
    create_response = client.post(
        "/api/users",
        json={"email": "demo@example.com", "full_name": "Demo User"},
    )
    list_response = client.get("/api/users")

    assert create_response.status_code == 201
    assert create_response.json()["email"] == "demo@example.com"
    assert list_response.status_code == 200
    assert len(list_response.json()) == 1
