
import json
import allure

from pathlib import Path
from jsonschema import validate

from api.endpoints.auth_endpoints import AuthEndpoints


# Load authentication test data
DATA_FILE = (
    Path(__file__).resolve().parents[2]
    / "test_data"
    / "auth_data.json"
)

with open(DATA_FILE, "r", encoding="utf-8") as file:
    AUTH_DATA = json.load(file)


# Load authentication response schema
SCHEMA_FILE = (
    Path(__file__).resolve().parents[2]
    / "api"
    / "schemas"
    / "auth_schema.json"
)

with open(SCHEMA_FILE, "r", encoding="utf-8") as file:
    AUTH_SCHEMA = json.load(file)


@allure.feature("Authentication API")
@allure.story("User Login")
@allure.severity(allure.severity_level.CRITICAL)
def test_valid_login(api_client):
    """Verify login using valid credentials."""

    with allure.step("Send login request with valid credentials"):
        response = api_client.post(
            AuthEndpoints.LOGIN,
            AUTH_DATA["valid_credentials"]
        )

    with allure.step("Validate login response"):
        assert response.status_code == 200

        response_data = response.json()

        assert "accessToken" in response_data
        assert "refreshToken" in response_data

        validate(instance=response_data, schema=AUTH_SCHEMA)

        assert response_data["username"] == "emilys"

    allure.attach(
        json.dumps(response_data, indent=4),
        name="Valid Login Response",
        attachment_type=allure.attachment_type.JSON
    )

    print("\n========== VALID LOGIN ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Username: {response_data['username']}")
    print("Access Token Generated: YES")
    print("Refresh Token Generated: YES")
    print("Authentication Schema Validation: PASSED")
    print("================================")


@allure.feature("Authentication API")
@allure.story("Invalid Login")
@allure.severity(allure.severity_level.NORMAL)
def test_invalid_login(api_client):
    """Verify login using incorrect password."""

    response = api_client.post(
        AuthEndpoints.LOGIN,
        AUTH_DATA["invalid_credentials"]
    )

    assert response.status_code == 400

    response_data = response.json()
    assert "message" in response_data

    print("\n========== INVALID LOGIN ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Error Message: {response_data['message']}")
    print("===================================")


@allure.feature("Authentication API")
@allure.story("Missing Username")
@allure.severity(allure.severity_level.NORMAL)
def test_login_without_username(api_client):
    """Verify login without username."""

    response = api_client.post(
        AuthEndpoints.LOGIN,
        AUTH_DATA["missing_username"]
    )

    assert response.status_code == 400

    print("\n========== MISSING USERNAME ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    print("======================================")


@allure.feature("Authentication API")
@allure.story("Missing Password")
@allure.severity(allure.severity_level.NORMAL)
def test_login_without_password(api_client):
    """Verify login without password."""

    response = api_client.post(
        AuthEndpoints.LOGIN,
        AUTH_DATA["missing_password"]
    )

    assert response.status_code == 400

    print("\n========== MISSING PASSWORD ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    print("======================================")


@allure.feature("Authentication API")
@allure.story("Authenticated User Details")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_authenticated_user(api_client):
    """Verify authenticated user details using access token."""

    # Login to obtain access token
    login_response = api_client.post(
        AuthEndpoints.LOGIN,
        AUTH_DATA["valid_credentials"]
    )

    assert login_response.status_code == 200

    access_token = login_response.json()["accessToken"]

    # Send access token in Authorization header
    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    response = api_client.get(
        AuthEndpoints.GET_CURRENT_USER,
        headers=headers
    )

    assert response.status_code == 200

    user_data = response.json()

    assert user_data["username"] == "emilys"
    assert user_data["id"] > 0

    allure.attach(
        json.dumps(user_data, indent=4),
        name="Authenticated User Details",
        attachment_type=allure.attachment_type.JSON
    )

    print("\n========== AUTHENTICATED USER ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Username: {user_data['username']}")
    print(f"User ID: {user_data['id']}")
    print("Authenticated User Validation: PASSED")
    print("=======================================")


@allure.feature("Authentication API")
@allure.story("Refresh Authentication Token")
@allure.severity(allure.severity_level.CRITICAL)
def test_refresh_token(api_client):
    """Verify refresh token functionality."""

    # Login to obtain refresh token
    login_response = api_client.post(
        AuthEndpoints.LOGIN,
        AUTH_DATA["valid_credentials"]
    )

    assert login_response.status_code == 200

    refresh_token = login_response.json()["refreshToken"]

    # Send refresh token
    payload = {
        "refreshToken": refresh_token,
        "expiresInMins": 30
    }

    response = api_client.post(
        AuthEndpoints.REFRESH_TOKEN,
        payload
    )

    assert response.status_code == 200

    response_data = response.json()

    # Validate access token
    assert "accessToken" in response_data
    assert isinstance(response_data["accessToken"], str)
    assert response_data["accessToken"] != ""

    # Validate refresh token
    assert "refreshToken" in response_data
    assert isinstance(response_data["refreshToken"], str)
    assert response_data["refreshToken"] != ""

    allure.attach(
        json.dumps(response_data, indent=4),
        name="Refresh Token Response",
        attachment_type=allure.attachment_type.JSON
    )

    print("\n========== REFRESH TOKEN ==========")
    print(f"Status Code: {response.status_code}")
    print("Access Token Validation: PASSED")
    print("Refresh Token Validation: PASSED")
    print("===================================")


@allure.feature("Authentication API")
@allure.story("Unauthorized Access")
@allure.severity(allure.severity_level.CRITICAL)
def test_unauthorized_access(api_client):
    """Verify access is denied without an authentication token."""

    response = api_client.get(
        AuthEndpoints.GET_CURRENT_USER
    )

    assert response.status_code == 401

    print("\n========== UNAUTHORIZED ACCESS ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    print("Unauthorized Access Validation: PASSED")
    print("=========================================")
