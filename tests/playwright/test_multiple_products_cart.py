
from pages.playwright.login_page import LoginPage
from pages.playwright.inventory_page import InventoryPage
from pages.playwright.cart_page import CartPage


def test_add_multiple_products_to_cart(playwright_page):

    # Step 1: Login
    login = LoginPage(playwright_page)
    login.open_application()
    login.login("standard_user", "secret_sauce")

    # Step 2: Add two products
    inventory = InventoryPage(playwright_page)

    inventory.add_product_to_cart("Sauce Labs Backpack")
    inventory.add_product_to_cart("Sauce Labs Bike Light")

    # Step 3: Verify cart badge
    assert inventory.get_cart_count() == "2"

    # Step 4: Open cart
    inventory.open_cart()

    # Step 5: Verify cart contents
    cart = CartPage(playwright_page)
    cart.wait_for_cart_items(expected_count=2)

    assert cart.get_cart_item_count() == 2

    expected_names = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light"
    ]

    expected_prices = [29.99, 9.99]

    assert cart.get_product_names() == expected_names
    assert cart.get_product_prices() == expected_prices

    # Step 6: Verify total
    actual_total = sum(cart.get_product_prices())

    assert actual_total == 39.98
