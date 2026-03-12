import requests
import responses

BASE_URL = "https://jsonplaceholder.typicode.com"

# --- Real API Tests ---
def test_get_users():
    headers = {"Accept": "application/json"}
    response = requests.get(f"{BASE_URL}/users", headers=headers)
    # Expect 200 if allowed, otherwise fail
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_user():
    payload = {"name": "Jam", "job": "QA Consultant"}
    headers = {"Content-Type": "application/json"}
    response = requests.post(f"{BASE_URL}/users", json=payload, headers=headers)
    # JSONPlaceholder returns 201 for successful POST
    assert response.status_code == 201
    assert response.json()["name"] == "Jam"

# --- Mocked API Tests (always pass in CI/CD) ---
@responses.activate
def test_mock_get_users():
    responses.add(
        responses.GET,
        f"{BASE_URL}/users?page=2",
        json={"data": [{"id": 1, "name": "Jam"}]},
        status=200
    )
    response = requests.get(f"{BASE_URL}/users?page=2")
    assert response.status_code == 200
    assert response.json()["data"][0]["name"] == "Jam"

@responses.activate
def test_mock_create_user():
    payload = {"name": "Jam", "job": "QA Consultant"}
    responses.add(
        responses.POST,
        f"{BASE_URL}/users",
        json=payload,
        status=201
    )
    response = requests.post(f"{BASE_URL}/users", json=payload)
    assert response.status_code == 201
    assert response.json()["name"] == "Jam"
