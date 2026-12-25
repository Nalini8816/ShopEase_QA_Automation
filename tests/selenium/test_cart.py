
from pages.selenium.login_page import LoginPage
from pages.selenium.inventory_page import InventoryPage
from pages.selenium.cart_page import CartPage


def test_remove_product_from_cart(selenium_driver):

    # Login
    login = LoginPage(selenium_driver)
    login.open_application()
    login.login("standard_user", "secret_sauce")

    # Add product
    inventory = InventoryPage(selenium_driver)
    inventory.add_backpack_to_cart()

    # Open cart
    inventory.open_cart()

    # Verify product is present
    cart = CartPage(selenium_driver)
    cart.wait_for_cart_items(expected_count=1)

    assert cart.get_cart_item_count() == 1
    assert "Sauce Labs Backpack" in cart.get_product_names()

    # Remove product
    cart.remove_backpack()

    # Wait until product is removed
    cart.wait.until(
        lambda driver: cart.get_cart_item_count() == 0
    )

    # Verify cart is empty
    assert cart.get_cart_item_count() == 0
    assert cart.get_product_names() == []
