
from pages.playwright.login_page import LoginPage
from pages.playwright.inventory_page import InventoryPage
from pages.playwright.cart_page import CartPage


def test_remove_one_product_keep_other(playwright_page):

    # Login
    login = LoginPage(playwright_page)
    login.open_application()
    login.login("standard_user", "secret_sauce")

    # Add two products
    inventory = InventoryPage(playwright_page)

    inventory.add_product_to_cart("Sauce Labs Backpack")
    inventory.add_product_to_cart("Sauce Labs Bike Light")

    # Open cart
    inventory.open_cart()

    cart = CartPage(playwright_page)
    cart.wait_for_cart_items(expected_count=2)

    # Verify two products
    assert cart.get_cart_item_count() == 2

    # Remove backpack
    cart.remove_backpack()

    # Wait until one product remains
    playwright_page.locator(
        cart.CART_ITEMS
    ).nth(0).wait_for(state="visible")

    assert cart.get_cart_item_count() == 1

    # Verify remaining product
    assert cart.get_product_names() == [
        "Sauce Labs Bike Light"
    ]

    assert cart.get_product_prices() == [9.99]
