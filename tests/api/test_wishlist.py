
import allure

from utilities.wishlist_manager import WishlistManager
from api.endpoints.wishlist_endpoints import WishlistEndpoints


@allure.feature("Wishlist Module")
@allure.story("Add Product To Wishlist")
@allure.severity(allure.severity_level.CRITICAL)
def test_add_product_to_wishlist():

    wishlist = WishlistManager()

    result = wishlist.add_product(1)

    assert result is True
    assert 1 in wishlist.get_wishlist()

    print("\n========== ADD WISHLIST PRODUCT ==========")
    print(f"Product Added: {result}")
    print(f"Wishlist: {wishlist.get_wishlist()}")
    print("==========================================")


@allure.feature("Wishlist Module")
@allure.story("View Wishlist")
@allure.severity(allure.severity_level.CRITICAL)
def test_view_wishlist():

    wishlist = WishlistManager()

    wishlist.add_product(1)
    wishlist.add_product(2)

    products = wishlist.get_wishlist()

    assert products == [1, 2]

    print("\n========== VIEW WISHLIST ==========")
    print(f"Wishlist Products: {products}")
    print(f"Wishlist Count: {wishlist.get_wishlist_count()}")
    print("===================================")


@allure.feature("Wishlist Module")
@allure.story("Prevent Duplicate Products")
@allure.severity(allure.severity_level.NORMAL)
def test_prevent_duplicate_product():

    wishlist = WishlistManager()

    first_result = wishlist.add_product(1)
    second_result = wishlist.add_product(1)

    assert first_result is True
    assert second_result is False
    assert wishlist.get_wishlist_count() == 1

    print("\n========== DUPLICATE VALIDATION ==========")
    print(f"First Addition: {first_result}")
    print(f"Duplicate Addition: {second_result}")
    print(f"Wishlist Count: {wishlist.get_wishlist_count()}")
    print("==========================================")


@allure.feature("Wishlist Module")
@allure.story("Remove Product From Wishlist")
@allure.severity(allure.severity_level.CRITICAL)
def test_remove_product_from_wishlist():

    wishlist = WishlistManager()

    wishlist.add_product(1)
    wishlist.add_product(2)

    result = wishlist.remove_product(1)

    assert result is True
    assert 1 not in wishlist.get_wishlist()
    assert wishlist.get_wishlist() == [2]

    print("\n========== REMOVE WISHLIST PRODUCT ==========")
    print(f"Product Removed: {result}")
    print(f"Remaining Products: {wishlist.get_wishlist()}")
    print("=============================================")


@allure.feature("Wishlist Module")
@allure.story("Remove Non-Existing Product")
@allure.severity(allure.severity_level.NORMAL)
def test_remove_non_existing_product():

    wishlist = WishlistManager()

    result = wishlist.remove_product(999)

    assert result is False
    assert wishlist.get_wishlist_count() == 0

    print("\n========== REMOVE INVALID PRODUCT ==========")
    print(f"Removal Result: {result}")
    print("============================================")


@allure.feature("Wishlist Module")
@allure.story("Validate Product Against API")
@allure.severity(allure.severity_level.CRITICAL)
def test_validate_wishlist_product(api_client):

    wishlist = WishlistManager()

    wishlist.add_product(1)

    response = api_client.get(
        WishlistEndpoints.GET_PRODUCT_BY_ID
    )

    assert response.status_code == 200

    product_data = response.json()

    assert product_data["id"] in wishlist.get_wishlist()

    print("\n========== WISHLIST PRODUCT API VALIDATION ==========")
    print(f"Product ID: {product_data['id']}")
    print(f"Product Name: {product_data['title']}")
    print("Product API Validation: PASSED")
    print("=====================================================")


@allure.feature("Wishlist Module")
@allure.story("Validate Invalid Product")
@allure.severity(allure.severity_level.NORMAL)
def test_validate_invalid_wishlist_product(api_client):

    response = api_client.get(
        WishlistEndpoints.GET_INVALID_PRODUCT
    )

    assert response.status_code == 404

    print("\n========== INVALID WISHLIST PRODUCT ==========")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    print("Invalid Product Validation: PASSED")
    print("===============================================")


@allure.feature("Wishlist Module")
@allure.story("Clear Wishlist")
@allure.severity(allure.severity_level.NORMAL)
def test_clear_wishlist():

    wishlist = WishlistManager()

    wishlist.add_product(1)
    wishlist.add_product(2)
    wishlist.add_product(3)

    wishlist.clear_wishlist()

    assert wishlist.get_wishlist() == []
    assert wishlist.get_wishlist_count() == 0

    print("\n========== CLEAR WISHLIST ==========")
    print(f"Final Wishlist: {wishlist.get_wishlist()}")
    print(f"Wishlist Count: {wishlist.get_wishlist_count()}")
    print("====================================")
