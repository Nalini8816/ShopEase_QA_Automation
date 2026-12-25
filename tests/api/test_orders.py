
import allure
import json
from pathlib import Path
from jsonschema import validate

from api.endpoints.cart_endpoints import CartEndpoints




@allure.title("Verify GET Cart API")
@allure.description(
    "Verify that the GET Cart API returns valid cart details "
    "with the expected response structure."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Cart API")
@allure.story("Get Cart Details")
def test_get_order_details(api_client):

    with allure.step("Send GET request to Cart API"):
        response = api_client.get(CartEndpoints.GET_CART)

    with allure.step("Validate HTTP response status"):
        assert response.status_code == 200

    with allure.step("Validate cart response data"):
        data = response.json()

        assert data["id"] == 1
        assert "products" in data
        assert len(data["products"]) > 0

    with allure.step("Validate response using JSON Schema"):
        schema_path = (
            Path(__file__).resolve().parents[2]
            / "api"
            / "schemas"
            / "cart_schema.json"
        )

        with open(schema_path, "r", encoding="utf-8") as file:
            schema = json.load(file)

        validate(instance=data, schema=schema)

    allure.attach(
        response.request.method + " " + response.url,
        name="API Request",
        attachment_type=allure.attachment_type.TEXT
    )

    allure.attach(
        json.dumps(data, indent=4),
        name="API Response",
        attachment_type=allure.attachment_type.JSON
    )

    print("\nCart API and JSON Schema validation passed!")





@allure.title("Verify Cart Product Details")
@allure.description(
    "Verify that every product in the cart contains valid "
    "product ID, name, price, and quantity."
)
@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Cart API")
@allure.story("Validate Cart Products")
def test_validate_cart_product_details(api_client):

    with allure.step("Send GET request to Cart API"):
        response = api_client.get(CartEndpoints.GET_CART)

    with allure.step("Validate HTTP response status"):
        assert response.status_code == 200

    data = response.json()

    with allure.step("Validate cart product details"):
        assert "products" in data
        assert len(data["products"]) > 0

        for product in data["products"]:
            assert isinstance(product["id"], int)
            assert isinstance(product["title"], str)
            assert isinstance(product["price"], (int, float))
            assert isinstance(product["quantity"], int)

            assert product["price"] > 0
            assert product["quantity"] > 0

    with allure.step("Attach API request and response"):
        allure.attach(
            response.request.method + " " + response.url,
            name="API Request",
            attachment_type=allure.attachment_type.TEXT
        )

        allure.attach(
            json.dumps(data, indent=4),
            name="API Response",
            attachment_type=allure.attachment_type.JSON
        )

    print("\nAll cart product details validated successfully!")






@allure.title("Verify Invalid Cart API")
@allure.description(
    "Verify that requesting a cart with an invalid ID "
    "returns HTTP 404 and an appropriate error message."
)
@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Cart API")
@allure.story("Negative Cart Scenarios")
def test_get_invalid_cart(api_client):

    with allure.step("Send GET request with invalid cart ID"):
        response = api_client.get(CartEndpoints.GET_INVALID_CART)

    with allure.step("Validate HTTP 404 response"):
        assert response.status_code == 404

    data = response.json()

    with allure.step("Validate error response message"):
        assert "message" in data
        assert "not found" in data["message"].lower()

    with allure.step("Attach API request and response"):
        allure.attach(
            response.request.method + " " + response.url,
            name="API Request",
            attachment_type=allure.attachment_type.TEXT
        )

        allure.attach(
            json.dumps(data, indent=4),
            name="API Error Response",
            attachment_type=allure.attachment_type.JSON
        )

    print("\nInvalid Cart Response:", data)
    print("\nInvalid cart validation passed!")




@allure.title("Verify Create Cart API")
@allure.description(
    "Verify that a new cart can be created successfully "
    "with valid user and product details."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Cart API")
@allure.story("Create New Cart")
def test_create_new_cart(api_client):

    payload = {
        "userId": 1,
        "products": [
            {"id": 1, "quantity": 2},
            {"id": 2, "quantity": 1}
        ]
    }

    with allure.step("Send POST request to create a cart"):
        response = api_client.post(
            CartEndpoints.CREATE_CART, payload
        )

    with allure.step("Validate HTTP 201 response"):
        assert response.status_code == 201

    data = response.json()

    with allure.step("Validate created cart details"):
        assert data["userId"] == 1
        assert "id" in data
        assert len(data["products"]) == 2

        for product in data["products"]:
            assert product["quantity"] > 0

    with allure.step("Attach API request and response"):
        allure.attach(
            json.dumps(payload, indent=4),
            name="POST Request Payload",
            attachment_type=allure.attachment_type.JSON
        )

        allure.attach(
            json.dumps(data, indent=4),
            name="API Response",
            attachment_type=allure.attachment_type.JSON
        )

    print("\nCreated Cart Response:", data)
    print("\nNew Cart ID:", data["id"])
    print("\nCreate cart validation passed!")




@allure.title("Verify Update Cart API Using PUT")
@allure.description(
    "Verify that an existing cart can be updated using "
    "the PUT HTTP method with valid product details."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Cart API")
@allure.story("Update Cart Using PUT")
def test_update_cart_using_put(api_client):

    payload = {
        "merge": True,
        "products": [
            {"id": 1, "quantity": 5}
        ]
    }

    with allure.step("Send PUT request to update cart"):
        response = api_client.put(
            CartEndpoints.UPDATE_CART, payload
        )

    with allure.step("Validate HTTP response status"):
        assert response.status_code == 200

    data = response.json()

    with allure.step("Validate updated cart details"):
        assert data["id"] == 1
        assert "products" in data
        assert len(data["products"]) > 0

        updated_product = next(
            (product for product in data["products"]
             if product["id"] == 1),
            None
        )

        assert updated_product is not None
        assert updated_product["quantity"] == 5

    with allure.step("Attach API request and response"):
        allure.attach(
            json.dumps(payload, indent=4),
            name="PUT Request Payload",
            attachment_type=allure.attachment_type.JSON
        )

        allure.attach(
            json.dumps(data, indent=4),
            name="PUT API Response",
            attachment_type=allure.attachment_type.JSON
        )

    print("\nPUT Response:", data)
    print("\nCart ID:", data["id"])
    print("\nUpdated product quantity:", updated_product["quantity"])
    print("\nPUT cart validation passed!")




@allure.title("Verify Update Cart API Using PATCH")
@allure.description(
    "Verify that an existing cart can be partially updated "
    "using the PATCH HTTP method."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Cart API")
@allure.story("Update Cart Using PATCH")
def test_update_cart_using_patch(api_client):

    payload = {
        "merge": True,
        "products": [
            {"id": 1, "quantity": 3}
        ]
    }

    with allure.step("Send PATCH request to update cart"):
        response = api_client.patch(
            CartEndpoints.UPDATE_CART, payload
        )

    with allure.step("Validate HTTP response status"):
        assert response.status_code == 200

    data = response.json()

    with allure.step("Validate partially updated cart"):
        assert data["id"] == 1
        assert "products" in data

        updated_product = next(
            (product for product in data["products"]
             if product["id"] == 1),
            None
        )

        assert updated_product is not None
        assert updated_product["quantity"] == 3

    with allure.step("Attach API request and response"):
        allure.attach(
            json.dumps(payload, indent=4),
            name="PATCH Request Payload",
            attachment_type=allure.attachment_type.JSON
        )

        allure.attach(
            json.dumps(data, indent=4),
            name="PATCH API Response",
            attachment_type=allure.attachment_type.JSON
        )

    print("\nPATCH Response:", data)
    print("\nCart ID:", data["id"])
    print("\nUpdated product quantity:", updated_product["quantity"])
    print("\nPATCH cart validation passed!")





@allure.title("Verify Delete Cart API")
@allure.description(
    "Verify that an existing cart can be deleted successfully "
    "and the API returns deletion confirmation."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Cart API")
@allure.story("Delete Cart")
def test_delete_cart(api_client):

    with allure.step("Send DELETE request to Cart API"):
        response = api_client.delete(CartEndpoints.DELETE_CART)

    with allure.step("Validate HTTP response status"):
        assert response.status_code == 200

    data = response.json()

    with allure.step("Validate deletion confirmation"):
        assert data["id"] == 1
        assert data["isDeleted"] is True
        assert data["deletedOn"] is not None

    with allure.step("Attach API request and response"):
        allure.attach(
            response.request.method + " " + response.url,
            name="DELETE API Request",
            attachment_type=allure.attachment_type.TEXT
        )

        allure.attach(
            json.dumps(data, indent=4),
            name="DELETE API Response",
            attachment_type=allure.attachment_type.JSON
        )

    print("\nDeleted Cart Response:", data)
    print("\nDeleted Cart ID:", data["id"])
    print("\nIs Deleted:", data["isDeleted"])
    print("\nDELETE cart validation passed!")
