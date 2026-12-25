import json
import allure

from pathlib import Path
from jsonschema import Draft202012Validator, validate
from referencing import Registry, Resource

from api.endpoints.product_endpoints import ProductEndpoints



@allure.title("Verify GET All Products API")
@allure.description(
    "Verify that the Products API returns all products "
    "and its response follows the defined JSON Schema."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Products API")
@allure.story("Get All Products and Schema Validation")
def test_get_all_products(api_client):

    allure.dynamic.title("Verify GET All Products API")

    allure.dynamic.description(
        "Verify that the GET All Products API returns "
        "a successful response and validates the response "
        "against the JSON Schema."
    )

    allure.dynamic.severity(allure.severity_level.CRITICAL)
    allure.dynamic.feature("Products API")
    allure.dynamic.story("Get All Products and Schema Validation")

    # Step 1: Send GET request
    with allure.step("Send GET request to retrieve all products"):

        response = api_client.get(
            ProductEndpoints.GET_ALL_PRODUCTS
        )

        data = response.json()

        assert response.status_code == 200

    # Step 2: Validate response structure
    with allure.step("Validate API response structure"):

        assert "products" in data
        assert "total" in data
        assert "skip" in data
        assert "limit" in data

        assert isinstance(data["products"], list)
        assert len(data["products"]) > 0

    # Step 3: Load products list JSON Schema
    with allure.step("Load products list JSON Schema"):

        schema_path = (
            Path(__file__).resolve().parents[2]
            / "api"
            / "schemas"
            / "products_list_schema.json"
        )

        with open(
            schema_path,
            "r",
            encoding="utf-8"
        ) as file:
            products_list_schema = json.load(file)

        # Load individual product schema
        product_schema_path = (
            schema_path.parent / "product_schema.json"
        )

        with open(
            product_schema_path,
            "r",
            encoding="utf-8"
        ) as file:
            product_schema = json.load(file)

    # Step 4: Resolve the local JSON Schema reference
    with allure.step("Validate products response against JSON Schema"):

        registry = Registry().with_resource(
            uri="product_schema.json",
            resource=Resource.from_contents(product_schema)
        )

        validator = Draft202012Validator(
            products_list_schema,
            registry=registry
        )

        validator.validate(data)

    # Step 5: Attach request and response to Allure
    with allure.step("Attach API request and response details"):

        allure.attach(
            ProductEndpoints.GET_ALL_PRODUCTS,
            name="API Endpoint",
            attachment_type=allure.attachment_type.TEXT
        )

        allure.attach(
            json.dumps(data, indent=4),
            name="API Response",
            attachment_type=allure.attachment_type.JSON
        )

        allure.attach(
            json.dumps(products_list_schema, indent=4),
            name="Products List JSON Schema",
            attachment_type=allure.attachment_type.JSON
        )

        allure.attach(
            json.dumps(product_schema, indent=4),
            name="Individual Product JSON Schema",
            attachment_type=allure.attachment_type.JSON
        )

    # Step 6: Print execution details
    print("\n========== GET ALL PRODUCTS ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Total Products: {data['total']}")
    print(f"Returned Products: {len(data['products'])}")
    print(f"Limit: {data['limit']}")
    print(f"First Product: {data['products'][0]['title']}")
    print("Products List JSON Schema Validation: PASSED")
    print("Individual Product JSON Schema Validation: PASSED")
    print("======================================")




@allure.title("Verify GET Product By ID API")
@allure.description(
    "Verify that the Products API returns the correct product "
    "and that its response follows the defined JSON Schema."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Products API")
@allure.story("Get Product By ID and Schema Validation")
def test_get_product_by_id(api_client):

    with allure.step("Send GET request for product ID 1"):
        response = api_client.get(
            ProductEndpoints.GET_PRODUCT_BY_ID
        )

    with allure.step("Validate HTTP response status"):
        assert response.status_code == 200

    data = response.json()

    with allure.step("Validate product details"):
        assert data["id"] == 1
        assert data["title"] == "Essence Mascara Lash Princess"
        assert data["price"] > 0
        assert isinstance(data["title"], str)

    with allure.step("Load Product JSON Schema"):
        schema_path = (
            Path(__file__).resolve().parents[2]
            / "api"
            / "schemas"
            / "product_schema.json"
        )

        with open(schema_path, "r", encoding="utf-8") as file:
            product_schema = json.load(file)

    with allure.step("Validate product response against JSON Schema"):
        validate(
            instance=data,
            schema=product_schema
        )

    with allure.step("Attach API request and response"):
        allure.attach(
            response.request.method + " " + response.url,
            name="GET Product By ID Request",
            attachment_type=allure.attachment_type.TEXT
        )

        allure.attach(
            response.text,
            name="GET Product By ID Response",
            attachment_type=allure.attachment_type.JSON
        )

        allure.attach(
            json.dumps(product_schema, indent=4),
            name="Product JSON Schema",
            attachment_type=allure.attachment_type.JSON
        )

    print("\nProduct ID:", data["id"])
    print("Product Name:", data["title"])
    print("Product Price:", data["price"])
    print("\nProduct JSON Schema validation passed!")



@allure.title("Verify Product Search API")
@allure.description(
    "Verify that the Products Search API returns matching "
    "products based on a search keyword."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Products API")
@allure.story("Search Products")
def test_search_products(api_client):

    search_keyword = "phone"

    with allure.step("Send product search request"):
        response = api_client.get(
            ProductEndpoints.SEARCH_PRODUCTS,
            params={"q": search_keyword}
        )

    with allure.step("Validate HTTP response status"):
        assert response.status_code == 200

    data = response.json()

    with allure.step("Validate search response structure"):
        assert "products" in data
        assert isinstance(data["products"], list)
        assert "total" in data
        assert data["total"] > 0

    with allure.step("Validate search results"):
        matching_products = [
            product
            for product in data["products"]
            if search_keyword.lower() in (
                product["title"] + " " +
                product.get("description", "")
            ).lower()
        ]

        assert len(matching_products) > 0

    with allure.step("Attach API request and response"):
        allure.attach(
            response.request.method + " " + response.url,
            name="Product Search Request",
            attachment_type=allure.attachment_type.TEXT
        )

        allure.attach(
            response.text,
            name="Product Search Response",
            attachment_type=allure.attachment_type.JSON
        )

    print("\nSearch Keyword:", search_keyword)
    print("Total Results:", data["total"])
    print("Products Returned:", len(data["products"]))
    print("Matching Products:", len(matching_products))

    for product in data["products"]:
        print("-", product["title"])

    print("\nProduct Search validation passed!")


@allure.title("Verify GET Products With Limit API")
@allure.description(
    "Verify that the Products API supports pagination "
    "and returns the requested number of products."
)
@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Products API")
@allure.story("Get Products With Limit")
def test_get_products_with_limit(api_client):

    with allure.step("Send GET request with product limit"):
        response = api_client.get(
            ProductEndpoints.GET_PRODUCTS_WITH_LIMIT
        )

    with allure.step("Validate HTTP response status"):
        assert response.status_code == 200

    data = response.json()

    with allure.step("Validate pagination response"):
        assert "products" in data
        assert isinstance(data["products"], list)
        assert len(data["products"]) == 10
        assert data["limit"] == 10
        assert data["total"] > 0

    with allure.step("Validate returned product details"):
        for product in data["products"]:
            assert "id" in product
            assert "title" in product
            assert "price" in product

    with allure.step("Attach API request and response"):
        allure.attach(
            response.request.method + " " + response.url,
            name="Products Pagination Request",
            attachment_type=allure.attachment_type.TEXT
        )

        allure.attach(
            response.text,
            name="Products Pagination Response",
            attachment_type=allure.attachment_type.JSON
        )

    print("\nTotal Products:", data["total"])
    print("Requested Limit:", data["limit"])
    print("Products Returned:", len(data["products"]))
    print("\nProducts pagination validation passed!")


@allure.title("Verify GET Invalid Product ID API")
@allure.description(
    "Verify that the Products API handles an invalid product ID "
    "and returns the expected not-found response."
)
@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Products API")
@allure.story("Negative Product Scenarios")
def test_get_invalid_product(api_client):

    with allure.step("Send GET request with invalid product ID"):
        response = api_client.get(
            ProductEndpoints.GET_INVALID_PRODUCT
        )

    with allure.step("Validate HTTP response status"):
        assert response.status_code == 404

    data = response.json()

    with allure.step("Validate error response"):
        assert "message" in data
        assert "not found" in data["message"].lower()

    with allure.step("Attach API request and response"):
        allure.attach(
            response.request.method + " " + response.url,
            name="Invalid Product Request",
            attachment_type=allure.attachment_type.TEXT
        )

        allure.attach(
            response.text,
            name="Invalid Product Response",
            attachment_type=allure.attachment_type.JSON
        )

    print("\nInvalid Product ID: 999999")
    print("HTTP Status Code:", response.status_code)
    print("Error Message:", data["message"])
    print("\nInvalid Product validation passed!")
