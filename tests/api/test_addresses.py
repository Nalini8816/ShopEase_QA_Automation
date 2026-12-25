
import json
import allure

from pathlib import Path
from jsonschema import validate

from api.endpoints.address_endpoints import AddressEndpoints


# Load address JSON Schema
SCHEMA_FILE = (
    Path(__file__).resolve().parents[2]
    / "api"
    / "schemas"
    / "address_schema.json"
)

with open(SCHEMA_FILE, "r", encoding="utf-8") as file:
    ADDRESS_SCHEMA = json.load(file)


@allure.feature("Address API")
@allure.story("Get All User Addresses")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_all_addresses(api_client):
    """Verify addresses are available in user records."""

    response = api_client.get(
        AddressEndpoints.GET_ALL_ADDRESSES
    )

    assert response.status_code == 200

    response_data = response.json()

    assert "users" in response_data
    assert len(response_data["users"]) > 0

    address_count = 0

    for user in response_data["users"]:
        assert "address" in user

        validate(
            instance=user["address"],
            schema=ADDRESS_SCHEMA
        )

        address_count += 1

    allure.attach(
        json.dumps(response_data, indent=4),
        name="All Users Address Response",
        attachment_type=allure.attachment_type.JSON
    )

    print("\n========== GET ALL ADDRESSES ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Users Returned: {len(response_data['users'])}")
    print(f"Addresses Validated: {address_count}")
    print("Address Schema Validation: PASSED")
    print("======================================")


@allure.feature("Address API")
@allure.story("Get Address By User ID")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_address_by_user_id(api_client):
    """Verify address details for a specific user."""

    response = api_client.get(
        AddressEndpoints.GET_ADDRESS_BY_USER_ID
    )

    assert response.status_code == 200

    user_data = response.json()

    assert user_data["id"] == 1
    assert "address" in user_data

    address_data = user_data["address"]

    validate(
        instance=address_data,
        schema=ADDRESS_SCHEMA
    )

    allure.attach(
        json.dumps(address_data, indent=4),
        name="Address By User ID",
        attachment_type=allure.attachment_type.JSON
    )

    print("\n========== ADDRESS BY USER ID ==========")
    print(f"Status Code: {response.status_code}")
    print(f"User ID: {user_data['id']}")
    print(f"City: {address_data['city']}")
    print(f"State: {address_data['state']}")
    print(f"Country: {address_data['country']}")
    print("Address Schema Validation: PASSED")
    print("========================================")


@allure.feature("Address API")
@allure.story("Validate Address Fields")
@allure.severity(allure.severity_level.CRITICAL)
def test_validate_address_fields(api_client):
    """Validate individual address fields."""

    response = api_client.get(
        AddressEndpoints.GET_ADDRESS_BY_USER_ID
    )

    assert response.status_code == 200

    address_data = response.json()["address"]

    assert isinstance(address_data["address"], str)
    assert address_data["address"].strip() != ""

    assert isinstance(address_data["city"], str)
    assert address_data["city"].strip() != ""

    assert isinstance(address_data["state"], str)
    assert address_data["state"].strip() != ""

    assert isinstance(address_data["postalCode"], str)
    assert address_data["postalCode"].strip() != ""

    assert isinstance(address_data["country"], str)
    assert address_data["country"].strip() != ""

    print("\n========== ADDRESS FIELD VALIDATION ==========")
    print(f"Address: {address_data['address']}")
    print(f"City: {address_data['city']}")
    print(f"State: {address_data['state']}")
    print(f"Postal Code: {address_data['postalCode']}")
    print(f"Country: {address_data['country']}")
    print("Address Field Validation: PASSED")
    print("==============================================")


@allure.feature("Address API")
@allure.story("Search Users With Addresses")
@allure.severity(allure.severity_level.NORMAL)
def test_search_users_with_addresses(api_client):
    """Verify searched users contain valid address information."""

    response = api_client.get(
        AddressEndpoints.SEARCH_USERS_WITH_ADDRESSES
    )

    assert response.status_code == 200

    response_data = response.json()

    assert "users" in response_data
    assert len(response_data["users"]) > 0

    for user in response_data["users"]:
        assert "address" in user

        validate(
            instance=user["address"],
            schema=ADDRESS_SCHEMA
        )

    print("\n========== SEARCH USERS WITH ADDRESSES ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Users Found: {len(response_data['users'])}")
    print("Address Validation: PASSED")
    print("=================================================")


@allure.feature("Address API")
@allure.story("Address Pagination")
@allure.severity(allure.severity_level.NORMAL)
def test_get_addresses_with_limit(api_client):
    """Verify address information in paginated user results."""

    response = api_client.get(
        AddressEndpoints.GET_ADDRESSES_WITH_LIMIT
    )

    assert response.status_code == 200

    response_data = response.json()

    assert "users" in response_data
    assert response_data["limit"] == 10
    assert len(response_data["users"]) == 10

    for user in response_data["users"]:
        validate(
            instance=user["address"],
            schema=ADDRESS_SCHEMA
        )

    print("\n========== ADDRESS PAGINATION ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Requested Limit: {response_data['limit']}")
    print(f"Users Returned: {len(response_data['users'])}")
    print("Address Validation: PASSED")
    print("========================================")


@allure.feature("Address API")
@allure.story("Invalid Address User ID")
@allure.severity(allure.severity_level.NORMAL)
def test_get_invalid_address(api_client):
    """Verify invalid user ID returns 404."""

    response = api_client.get(
        AddressEndpoints.GET_INVALID_ADDRESS
    )

    assert response.status_code == 404

    response_data = response.json()

    assert "message" in response_data

    print("\n========== INVALID ADDRESS USER ID ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Error Message: {response_data['message']}")
    print("Invalid User Validation: PASSED")
    print("=============================================")
