
import pytest

from pages.playwright.login_page import LoginPage
from pages.playwright.inventory_page import InventoryPage
from pages.playwright.cart_page import CartPage
from pages.playwright.checkout_page import CheckoutPage


@pytest.mark.playwright
@pytest.mark.smoke
def test_complete_purchase(playwright_page):

    # Step 1: Login
    login = LoginPage(playwright_page)

    login.open_application()

    login.login("standard_user", "secret_sauce")

    assert login.is_login_successful()

    # Step 2: Add product
    inventory = InventoryPage(playwright_page)

    inventory.add_backpack_to_cart()


    assert inventory.get_cart_count() == "1"

    inventory.open_cart()

    # Step 3: Validate cart
    cart = CartPage(playwright_page)

    print("Current URL:", playwright_page.url)
    print(
    "Cart item count:",
    playwright_page.locator(".cart_item").count()
)
    print(
    "Inventory item count:",
    playwright_page.locator(
        '[data-test="inventory-item"]'
    ).count()
)
    print(
    "Cart page content:",
    playwright_page.locator("body").inner_text()
)


    assert cart.get_cart_item_count() == 1

    assert "Sauce Labs Backpack" in cart.get_product_names()

    assert cart.get_product_prices() == [29.99]

    # Step 4: Proceed to checkout
    cart.proceed_to_checkout()

    checkout = CheckoutPage(playwright_page)

    checkout.enter_customer_information(
        first_name="Nalinikanta",
        last_name="Prusty",
        postal_code="560001"
    )

    checkout.continue_checkout()

    # Step 5: Finish order
    checkout.finish_order()

    # Step 6: Validate confirmation
    assert (
        checkout.get_confirmation_message()
        == "Thank you for your order!"
    )
