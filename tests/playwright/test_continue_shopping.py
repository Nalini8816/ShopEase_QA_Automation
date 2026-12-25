
from pages.playwright.login_page import LoginPage
from pages.playwright.inventory_page import InventoryPage
from pages.playwright.cart_page import CartPage


def test_continue_shopping(playwright_page):

    # Step 1: Login
    login = LoginPage(playwright_page)
    login.open_application()
    login.login("standard_user", "secret_sauce")

    # Step 2: Add backpack to cart
    inventory = InventoryPage(playwright_page)
    inventory.add_backpack_to_cart()

    # Step 3: Open cart
    inventory.open_cart()

    # Step 4: Verify cart contents
    cart = CartPage(playwright_page)

    cart.wait_for_cart_items(expected_count=1)

    assert cart.get_cart_item_count() == 1
    assert "Sauce Labs Backpack" in cart.get_product_names()

    # Step 5: Continue shopping
    cart.continue_shopping()

    playwright_page.wait_for_url("**/inventory.html")

    # Step 6: Verify inventory page
    assert "inventory.html" in playwright_page.url
    assert inventory.get_product_count() == 6

    # Step 7: Verify cart badge
    assert inventory.get_cart_count() == "1"
