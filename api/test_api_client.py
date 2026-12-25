
from api.clients.api_client import APIClient

BASE_URL = "https://dummyjson.com"


def test_api_client_get():
    client = APIClient(BASE_URL)

    try:
        response = client.get("/carts/1")

        assert response.status_code == 200

        data = response.json()

        assert data["id"] == 1

        print("Status Code:", response.status_code)
        print("Cart ID:", data["id"])

    finally:
        client.close()
