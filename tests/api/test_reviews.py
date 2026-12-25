
import json
import allure

from pathlib import Path
from jsonschema import validate, FormatChecker

from api.endpoints.review_endpoints import ReviewEndpoints


# Load review JSON Schema
SCHEMA_FILE = (
    Path(__file__).resolve().parents[2]
    / "api"
    / "schemas"
    / "review_schema.json"
)

with open(SCHEMA_FILE, "r", encoding="utf-8") as file:
    REVIEW_SCHEMA = json.load(file)


# Validate review structure and formats
def validate_review(review):
    validate(
        instance=review,
        schema=REVIEW_SCHEMA,
        format_checker=FormatChecker()
    )


@allure.feature("Review API")
@allure.story("Get All Product Reviews")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_all_product_reviews(api_client):
    """Verify reviews for all products."""

    response = api_client.get(
        ReviewEndpoints.GET_ALL_PRODUCT_REVIEWS
    )

    assert response.status_code == 200

    response_data = response.json()

    assert "products" in response_data
    assert len(response_data["products"]) > 0

    total_reviews = 0

    for product in response_data["products"]:
        assert "reviews" in product

        for review in product["reviews"]:
            validate_review(review)
            total_reviews += 1

    allure.attach(
        json.dumps(response_data, indent=4),
        name="All Product Reviews Response",
        attachment_type=allure.attachment_type.JSON
    )

    print("\n========== ALL PRODUCT REVIEWS ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Products Returned: {len(response_data['products'])}")
    print(f"Reviews Validated: {total_reviews}")
    print("Review Schema Validation: PASSED")
    print("=========================================")


@allure.feature("Review API")
@allure.story("Get Reviews By Product ID")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_reviews_by_product_id(api_client):
    """Verify reviews for a specific product."""

    response = api_client.get(
        ReviewEndpoints.GET_REVIEWS_BY_PRODUCT_ID
    )

    assert response.status_code == 200

    product_data = response.json()

    assert product_data["id"] == 1
    assert "reviews" in product_data
    assert len(product_data["reviews"]) > 0

    for review in product_data["reviews"]:
        validate_review(review)

    allure.attach(
        json.dumps(product_data["reviews"], indent=4),
        name="Product Reviews",
        attachment_type=allure.attachment_type.JSON
    )

    print("\n========== REVIEWS BY PRODUCT ID ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Product ID: {product_data['id']}")
    print(f"Product Name: {product_data['title']}")
    print(f"Reviews Found: {len(product_data['reviews'])}")
    print("Review Validation: PASSED")
    print("===========================================")


@allure.feature("Review API")
@allure.story("Validate Review Ratings")
@allure.severity(allure.severity_level.CRITICAL)
def test_validate_review_ratings(api_client):
    """Verify all review ratings are between 1 and 5."""

    response = api_client.get(
        ReviewEndpoints.GET_REVIEWS_BY_PRODUCT_ID
    )

    assert response.status_code == 200

    reviews = response.json()["reviews"]

    for review in reviews:
        rating = review["rating"]

        assert isinstance(rating, int)
        assert 1 <= rating <= 5

    print("\n========== REVIEW RATING VALIDATION ==========")
    print(f"Reviews Checked: {len(reviews)}")
    print("All ratings are between 1 and 5")
    print("==============================================")


@allure.feature("Review API")
@allure.story("Validate Review Comments")
@allure.severity(allure.severity_level.NORMAL)
def test_validate_review_comments(api_client):
    """Verify review comments are not empty."""

    response = api_client.get(
        ReviewEndpoints.GET_REVIEWS_BY_PRODUCT_ID
    )

    assert response.status_code == 200

    reviews = response.json()["reviews"]

    for review in reviews:
        assert isinstance(review["comment"], str)
        assert review["comment"].strip() != ""

    print("\n========== REVIEW COMMENT VALIDATION ==========")
    print(f"Reviews Checked: {len(reviews)}")
    print("All review comments are valid")
    print("================================================")


@allure.feature("Review API")
@allure.story("Validate Reviewer Details")
@allure.severity(allure.severity_level.NORMAL)
def test_validate_reviewer_details(api_client):
    """Verify reviewer names and email addresses."""

    response = api_client.get(
        ReviewEndpoints.GET_REVIEWS_BY_PRODUCT_ID
    )

    assert response.status_code == 200

    reviews = response.json()["reviews"]

    for review in reviews:
        assert isinstance(review["reviewerName"], str)
        assert review["reviewerName"].strip() != ""

        assert isinstance(review["reviewerEmail"], str)
        assert "@" in review["reviewerEmail"]
        assert "." in review["reviewerEmail"].split("@")[-1]

    print("\n========== REVIEWER DETAILS ==========")
    print(f"Reviewers Checked: {len(reviews)}")
    print("Reviewer names and emails validated")
    print("======================================")


@allure.feature("Review API")
@allure.story("Search Products With Reviews")
@allure.severity(allure.severity_level.NORMAL)
def test_search_products_with_reviews(api_client):
    """Verify searched products contain valid reviews."""

    response = api_client.get(
        ReviewEndpoints.SEARCH_PRODUCTS_WITH_REVIEWS
    )

    assert response.status_code == 200

    response_data = response.json()

    assert "products" in response_data
    assert len(response_data["products"]) > 0

    for product in response_data["products"]:
        assert "reviews" in product

        for review in product["reviews"]:
            validate_review(review)

    print("\n========== SEARCH PRODUCTS WITH REVIEWS ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Products Found: {len(response_data['products'])}")
    print("Review Validation: PASSED")
    print("==================================================")


@allure.feature("Review API")
@allure.story("Review Pagination")
@allure.severity(allure.severity_level.NORMAL)
def test_get_reviews_with_limit(api_client):
    """Verify reviews in paginated product results."""

    response = api_client.get(
        ReviewEndpoints.GET_REVIEWS_WITH_LIMIT
    )

    assert response.status_code == 200

    response_data = response.json()

    assert "products" in response_data
    assert response_data["limit"] == 10
    assert len(response_data["products"]) == 10

    total_reviews = 0

    for product in response_data["products"]:
        for review in product["reviews"]:
            validate_review(review)
            total_reviews += 1

    print("\n========== REVIEW PAGINATION ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Products Returned: {len(response_data['products'])}")
    print(f"Reviews Validated: {total_reviews}")
    print("=======================================")


@allure.feature("Review API")
@allure.story("Invalid Product Review")
@allure.severity(allure.severity_level.NORMAL)
def test_get_invalid_product_reviews(api_client):
    """Verify invalid product ID returns 404."""

    response = api_client.get(
        ReviewEndpoints.GET_INVALID_PRODUCT_REVIEWS
    )

    assert response.status_code == 404

    response_data = response.json()

    assert "message" in response_data

    print("\n========== INVALID PRODUCT REVIEWS ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Error Message: {response_data['message']}")
    print("Invalid Product Validation: PASSED")
    print("=============================================")
