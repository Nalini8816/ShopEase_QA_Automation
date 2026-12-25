
from pages.playwright.login_page import LoginPage
from pages.playwright.inventory_page import InventoryPage
from pages.playwright.cart_page import CartPage


def test_remove_product_from_cart(playwright_page):

    # Login
    login = LoginPage(playwright_page)
    login.open_application()
    login.login("standard_user", "secret_sauce")

    # Add product
    inventory = InventoryPage(playwright_page)
    inventory.add_backpack_to_cart()

    # Open cart
    inventory.open_cart()

    # Verify product is present
    cart = CartPage(playwright_page)
    cart.wait_for_cart_items(expected_count=1)

    assert cart.get_cart_item_count() == 1
    assert "Sauce Labs Backpack" in cart.get_product_names()

    # Remove product
    cart.remove_backpack()
    cart.page.wait_for_timeout(300)

    # Verify product is removed
    assert cart.get_cart_item_count() == 0
    assert cart.get_product_names() == []
