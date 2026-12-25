
import json
import allure

from pathlib import Path
from jsonschema import validate

from api.endpoints.user_endpoints import UserEndpoints


# =====================================================
# TEST 1: GET ALL USERS
# =====================================================

@allure.title("Verify GET All Users API")
@allure.description(
    "Verify that the Users API returns all users "
    "and validates the response against JSON Schema."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Users API")
@allure.story("Get All Users and Schema Validation")
def test_get_all_users(api_client):

    with allure.step("Send GET request to retrieve all users"):

        response = api_client.get(
            UserEndpoints.GET_ALL_USERS
        )

        data = response.json()

        assert response.status_code == 200

    with allure.step("Validate API response structure"):

        assert "users" in data
        assert "total" in data
        assert "skip" in data
        assert "limit" in data

        assert isinstance(data["users"], list)
        assert len(data["users"]) > 0

    with allure.step("Load Users List JSON Schema"):

        schema_path = (
            Path(__file__).resolve().parents[2]
            / "api"
            / "schemas"
            / "users_list_schema.json"
        )

        with open(
            schema_path,
            "r",
            encoding="utf-8"
        ) as file:

            users_list_schema = json.load(file)

    with allure.step("Validate users response against JSON Schema"):

        validate(
            instance=data,
            schema=users_list_schema
        )

    with allure.step("Attach API request and response"):

        allure.attach(
            UserEndpoints.GET_ALL_USERS,
            name="API Endpoint",
            attachment_type=allure.attachment_type.TEXT
        )

        allure.attach(
            json.dumps(data, indent=4),
            name="Users API Response",
            attachment_type=allure.attachment_type.JSON
        )

        allure.attach(
            json.dumps(users_list_schema, indent=4),
            name="Users List JSON Schema",
            attachment_type=allure.attachment_type.JSON
        )

    print("\n========== GET ALL USERS ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Total Users: {data['total']}")
    print(f"Users Returned: {len(data['users'])}")
    print(f"Limit: {data['limit']}")

    print(
        "First User:",
        data["users"][0]["firstName"],
        data["users"][0]["lastName"]
    )

    print("Users List JSON Schema Validation: PASSED")
    print("===================================")


# =====================================================
# TEST 2: GET USER BY ID
# =====================================================

@allure.title("Verify GET User By ID API")
@allure.description(
    "Verify that the Users API returns the correct user "
    "and validates the response against JSON Schema."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Users API")
@allure.story("Get User By ID and Schema Validation")
def test_get_user_by_id(api_client):

    with allure.step("Send GET request for user ID 1"):

        response = api_client.get(
            UserEndpoints.GET_USER_BY_ID
        )

        data = response.json()

    with allure.step("Validate HTTP response status"):

        assert response.status_code == 200

    with allure.step("Validate user details"):

        assert data["id"] == 1
        assert isinstance(data["firstName"], str)
        assert isinstance(data["lastName"], str)
        assert isinstance(data["email"], str)
        assert "@" in data["email"]

    with allure.step("Load User JSON Schema"):

        schema_path = (
            Path(__file__).resolve().parents[2]
            / "api"
            / "schemas"
            / "users_list_schema.json"
        )

        with open(
            schema_path,
            "r",
            encoding="utf-8"
        ) as file:

            users_list_schema = json.load(file)

        user_schema = (
            users_list_schema["properties"]["users"]["items"]
        )

    with allure.step("Validate user response against JSON Schema"):

        validate(
            instance=data,
            schema=user_schema
        )

    with allure.step("Attach API request and response"):

        allure.attach(
            UserEndpoints.GET_USER_BY_ID,
            name="API Endpoint",
            attachment_type=allure.attachment_type.TEXT
        )

        allure.attach(
            json.dumps(data, indent=4),
            name="User API Response",
            attachment_type=allure.attachment_type.JSON
        )

        allure.attach(
            json.dumps(user_schema, indent=4),
            name="User JSON Schema",
            attachment_type=allure.attachment_type.JSON
        )

    print("\n========== GET USER BY ID ==========")
    print(f"Status Code: {response.status_code}")
    print(f"User ID: {data['id']}")
    print(f"First Name: {data['firstName']}")
    print(f"Last Name: {data['lastName']}")
    print(f"Email: {data['email']}")
    print("User JSON Schema Validation: PASSED")
    print("====================================")


# =====================================================
# TEST 3: SEARCH USERS
# =====================================================

@allure.title("Verify Search Users API")
@allure.description(
    "Verify that the Users API returns users matching "
    "the search keyword."
)
@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Users API")
@allure.story("Search Users")
def test_search_users(api_client):

    search_keyword = "John"

    with allure.step("Send GET request to search users"):

        response = api_client.get(
            UserEndpoints.SEARCH_USERS
        )

        data = response.json()

    with allure.step("Validate HTTP response status"):

        assert response.status_code == 200

    with allure.step("Validate search response structure"):

        assert "users" in data
        assert "total" in data
        assert isinstance(data["users"], list)
        assert data["total"] > 0

    with allure.step("Validate search results"):

        matching_users = [
            user for user in data["users"]
            if search_keyword.lower() in (
                user["firstName"] + " " + user["lastName"]
            ).lower()
        ]

        assert len(matching_users) > 0

    with allure.step("Attach search request and response"):

        allure.attach(
            UserEndpoints.SEARCH_USERS,
            name="Search Endpoint",
            attachment_type=allure.attachment_type.TEXT
        )

        allure.attach(
            json.dumps(data, indent=4),
            name="Search Users Response",
            attachment_type=allure.attachment_type.JSON
        )

    print("\n========== SEARCH USERS ==========")
    print(f"Search Keyword: {search_keyword}")
    print(f"Total Results: {data['total']}")
    print(f"Users Returned: {len(data['users'])}")
    print(f"Matching Users: {len(matching_users)}")

    for user in matching_users:
        print(
            f"- {user['firstName']} {user['lastName']}"
        )

    print("User Search Validation: PASSED")
    print("=================================")


# =====================================================
# TEST 4: USERS PAGINATION / LIMIT
# =====================================================

@allure.title("Verify GET Users With Limit API")
@allure.description(
    "Verify that the Users API returns the requested "
    "number of users using the limit parameter."
)
@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Users API")
@allure.story("Users Pagination and Limit")
def test_get_users_with_limit(api_client):

    requested_limit = 10

    with allure.step("Send GET request with limit parameter"):

        response = api_client.get(
            UserEndpoints.GET_USERS_WITH_LIMIT
        )

        data = response.json()

    with allure.step("Validate HTTP response status"):

        assert response.status_code == 200

    with allure.step("Validate pagination response"):

        assert "users" in data
        assert "total" in data
        assert "limit" in data
        assert "skip" in data

        assert data["limit"] == requested_limit
        assert len(data["users"]) == requested_limit
        assert data["total"] >= requested_limit

    with allure.step("Attach pagination request and response"):

        allure.attach(
            UserEndpoints.GET_USERS_WITH_LIMIT,
            name="Pagination Endpoint",
            attachment_type=allure.attachment_type.TEXT
        )

        allure.attach(
            json.dumps(data, indent=4),
            name="Pagination API Response",
            attachment_type=allure.attachment_type.JSON
        )

    print("\n========== USERS PAGINATION ==========")
    print(f"Total Users: {data['total']}")
    print(f"Requested Limit: {requested_limit}")
    print(f"Users Returned: {len(data['users'])}")
    print(f"Skip: {data['skip']}")
    print("Users Pagination Validation: PASSED")
    print("======================================")


# =====================================================
# TEST 5: INVALID USER ID
# =====================================================

@allure.title("Verify GET Invalid User API")
@allure.description(
    "Verify that requesting a non-existing user ID "
    "returns the expected 404 error response."
)
@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Users API")
@allure.story("Invalid User ID Negative Testing")
def test_get_invalid_user(api_client):

    with allure.step("Send GET request for invalid user ID"):

        response = api_client.get(
            UserEndpoints.GET_INVALID_USER
        )

        data = response.json()

    with allure.step("Validate HTTP 404 response"):

        assert response.status_code == 404

    with allure.step("Validate error response message"):

        assert "message" in data
        assert "not found" in data["message"].lower()

    with allure.step("Attach invalid user request and response"):

        allure.attach(
            UserEndpoints.GET_INVALID_USER,
            name="Invalid User Endpoint",
            attachment_type=allure.attachment_type.TEXT
        )

        allure.attach(
            json.dumps(data, indent=4),
            name="Invalid User API Response",
            attachment_type=allure.attachment_type.JSON
        )

    print("\n========== INVALID USER ==========")
    print("Invalid User ID: 999999")
    print(f"HTTP Status Code: {response.status_code}")
    print(f"Error Message: {data['message']}")
    print("Invalid User Validation: PASSED")
    print("=================================")
