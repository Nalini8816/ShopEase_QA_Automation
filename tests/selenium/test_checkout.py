
import pytest

from pages.selenium.login_page import LoginPage
from pages.selenium.inventory_page import InventoryPage
from pages.selenium.cart_page import CartPage
from pages.selenium.checkout_page import CheckoutPage


@pytest.mark.selenium
@pytest.mark.smoke
def test_complete_purchase(selenium_driver):

    # Step 1: Login
    login = LoginPage(selenium_driver)

    login.open_application()

    login.login("standard_user", "secret_sauce")

    assert login.is_login_successful()

    # Step 2: Add product
    inventory = InventoryPage(selenium_driver)

    inventory.add_backpack_to_cart()

    assert inventory.get_cart_count() == "1"

    inventory.open_cart()

    # Step 3: Validate cart
    cart = CartPage(selenium_driver)

    assert cart.get_cart_item_count() == 1

    assert "Sauce Labs Backpack" in cart.get_product_names()

    assert cart.get_product_prices() == [29.99]

    # Step 4: Proceed to checkout
    cart.proceed_to_checkout()

    checkout = CheckoutPage(selenium_driver)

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
