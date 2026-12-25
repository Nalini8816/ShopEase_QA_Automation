
import allure

from utilities.cart_manager import CartManager
from utilities.wishlist_manager import WishlistManager


@allure.title("Verify Complete Wishlist to Cart Integration")
@allure.description(
    "Verify that a product can be added to the wishlist, "
    "moved to the cart, and removed from the wishlist."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Cart and Wishlist Integration")
@allure.story("Move Wishlist Product to Cart")
def test_move_product_from_wishlist_to_cart():

    wishlist = WishlistManager()
    cart = CartManager()

    product_id = 1

    with allure.step("Add product to wishlist"):
        result = wishlist.add_product(product_id)

        assert result is True
        assert product_id in wishlist.get_wishlist()

        print("\nProduct added to wishlist:", wishlist.get_wishlist())

    with allure.step("Verify product exists in wishlist"):
        assert wishlist.get_wishlist_count() == 1

    with allure.step("Move product from wishlist to cart"):
        result = cart.add_product(product_id)

        assert result is True
        assert product_id in cart.get_cart()

        print("Product added to cart:", cart.get_cart())

    with allure.step("Verify product exists in cart"):
        assert cart.get_cart_count() == 1

    with allure.step("Remove product from wishlist"):
        result = wishlist.remove_product(product_id)

        assert result is True
        assert product_id not in wishlist.get_wishlist()

        print("Final wishlist:", wishlist.get_wishlist())

    with allure.step("Verify final cart and wishlist state"):
        assert wishlist.get_wishlist_count() == 0
        assert cart.get_cart_count() == 1
        assert product_id in cart.get_cart()

    print("\n========== INTEGRATION TEST SUMMARY ==========")
    print("Product ID:", product_id)
    print("Wishlist:", wishlist.get_wishlist())
    print("Cart:", cart.get_cart())
    print("Integration validation: PASSED")
    print("==============================================")



@allure.title("Verify Duplicate Product Prevention in Wishlist")
@allure.description(
    "Verify that adding the same product twice "
    "does not create duplicate wishlist entries."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Cart and Wishlist Integration")
@allure.story("Prevent Duplicate Wishlist Products")
def test_prevent_duplicate_product_in_wishlist():

    wishlist = WishlistManager()

    product_id = 1

    with allure.step("Add product to wishlist for the first time"):
        first_result = wishlist.add_product(product_id)

        assert first_result is True

    with allure.step("Add the same product again"):
        second_result = wishlist.add_product(product_id)

        assert second_result is False

    with allure.step("Verify wishlist contains only one product"):
        assert wishlist.get_wishlist() == [product_id]
        assert wishlist.get_wishlist_count() == 1

    print("\n========== DUPLICATE WISHLIST TEST ==========")
    print("First addition:", first_result)
    print("Second addition:", second_result)
    print("Final wishlist:", wishlist.get_wishlist())
    print("Wishlist count:", wishlist.get_wishlist_count())
    print("Duplicate prevention: PASSED")
    print("============================================")



@allure.title("Verify Multiple Wishlist Products Can Be Moved to Cart")
@allure.description(
    "Verify that multiple products can be added to the wishlist "
    "and transferred to the cart successfully."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Cart and Wishlist Integration")
@allure.story("Move Multiple Wishlist Products to Cart")
def test_move_multiple_wishlist_products_to_cart():

    wishlist = WishlistManager()
    cart = CartManager()

    product_ids = [1, 2, 3]

    with allure.step("Add multiple products to wishlist"):
        for product_id in product_ids:
            result = wishlist.add_product(product_id)
            assert result is True

        assert wishlist.get_wishlist() == product_ids

    with allure.step("Move all wishlist products to cart"):
        for product_id in wishlist.get_wishlist():
            result = cart.add_product(product_id)
            assert result is True

        assert cart.get_cart() == product_ids

    with allure.step("Clear transferred products from wishlist"):
        for product_id in product_ids:
            result = wishlist.remove_product(product_id)
            assert result is True

    with allure.step("Verify final cart and wishlist"):
        assert wishlist.get_wishlist_count() == 0
        assert cart.get_cart_count() == 3
        assert cart.get_cart() == product_ids

    print("\n========== MULTIPLE PRODUCT INTEGRATION ==========")
    print("Products transferred:", product_ids)
    print("Final wishlist:", wishlist.get_wishlist())
    print("Final cart:", cart.get_cart())
    print("Cart count:", cart.get_cart_count())
    print("Multiple product transfer: PASSED")
    print("==================================================")




@allure.title("Verify Cart Removal Does Not Affect Wishlist")
@allure.description(
    "Verify that removing a product from the cart "
    "does not remove the same product from the wishlist."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Cart and Wishlist Integration")
@allure.story("Independent Cart and Wishlist Management")
def test_remove_cart_product_without_changing_wishlist():

    wishlist = WishlistManager()
    cart = CartManager()

    product_id = 1

    with allure.step("Add product to wishlist"):
        assert wishlist.add_product(product_id) is True

    with allure.step("Add the same product to cart"):
        assert cart.add_product(product_id) is True

    with allure.step("Remove product from cart"):
        result = cart.remove_product(product_id)

        assert result is True
        assert product_id not in cart.get_cart()

    with allure.step("Verify wishlist remains unchanged"):
        assert product_id in wishlist.get_wishlist()
        assert wishlist.get_wishlist_count() == 1

    print("\n========== INDEPENDENT COLLECTION TEST ==========")
    print("Final cart:", cart.get_cart())
    print("Final wishlist:", wishlist.get_wishlist())
    print("Cart count:", cart.get_cart_count())
    print("Wishlist count:", wishlist.get_wishlist_count())
    print("Independent collection validation: PASSED")
    print("=================================================")




@allure.title("Verify Cart and Wishlist Can Be Cleared Independently")
@allure.description(
    "Verify that clearing the cart does not affect the wishlist "
    "and clearing the wishlist does not affect the cart."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Cart and Wishlist Integration")
@allure.story("Independent Cart and Wishlist Clearing")
def test_clear_cart_and_wishlist_independently():

    wishlist = WishlistManager()
    cart = CartManager()

    product_ids = [1, 2, 3]

    with allure.step("Add products to wishlist and cart"):
        for product_id in product_ids:
            assert wishlist.add_product(product_id) is True
            assert cart.add_product(product_id) is True

    with allure.step("Clear cart"):
        cart.clear_cart()

        assert cart.get_cart_count() == 0
        assert cart.get_cart() == []

    with allure.step("Verify wishlist remains unchanged"):
        assert wishlist.get_wishlist() == product_ids
        assert wishlist.get_wishlist_count() == 3

    with allure.step("Add products back to cart"):
        for product_id in product_ids:
            assert cart.add_product(product_id) is True

    with allure.step("Clear wishlist"):
        wishlist.clear_wishlist()

        assert wishlist.get_wishlist_count() == 0
        assert wishlist.get_wishlist() == []

    with allure.step("Verify cart remains unchanged"):
        assert cart.get_cart() == product_ids
        assert cart.get_cart_count() == 3

    print("\n========== INDEPENDENT CLEAR TEST ==========")
    print("Final cart:", cart.get_cart())
    print("Final wishlist:", wishlist.get_wishlist())
    print("Cart count:", cart.get_cart_count())
    print("Wishlist count:", wishlist.get_wishlist_count())
    print("Independent clearing validation: PASSED")
    print("============================================")
