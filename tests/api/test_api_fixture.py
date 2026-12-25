
def test_get_cart_using_fixture(api_client):

    response = api_client.get("/carts/1")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1

    print("\nStatus Code:", response.status_code)
    print("Cart ID:", data["id"])
