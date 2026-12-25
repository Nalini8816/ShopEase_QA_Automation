
import json
from pathlib import Path

from jsonschema import validate

from api.endpoints.cart_endpoints import CartEndpoints


def test_validate_cart_response_schema(api_client):

    response = api_client.get(CartEndpoints.GET_CART)

    assert response.status_code == 200

    response_data = response.json()

    schema_path = (
        Path(__file__).resolve().parents[2]
        / "api"
        / "schemas"
        / "cart_schema.json"
    )

    with open(schema_path, "r", encoding="utf-8") as file:
        schema = json.load(file)

    validate(
        instance=response_data,
        schema=schema
    )

    print("\nCart API response schema validation passed!")
