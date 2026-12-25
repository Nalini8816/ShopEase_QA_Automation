
from pages.selenium.login_page import LoginPage
from pages.selenium.inventory_page import InventoryPage
from pages.selenium.cart_page import CartPage


def test_remove_one_product_keep_other(selenium_driver):

    # Step 1: Login
    login = LoginPage(selenium_driver)
    login.open_application()
    login.login("standard_user", "secret_sauce")

    # Step 2: Add two products
    inventory = InventoryPage(selenium_driver)

    inventory.add_product_to_cart("Sauce Labs Backpack")
    inventory.add_product_to_cart("Sauce Labs Bike Light")

    # Step 3: Open cart
    inventory.open_cart()

    # Step 4: Verify two products
    cart = CartPage(selenium_driver)
    cart.wait_for_cart_items(expected_count=2)

    assert cart.get_cart_item_count() == 2

    # Step 5: Remove backpack
    cart.remove_backpack()

    # Step 6: Wait until one product remains
    cart.wait.until(
        lambda driver: cart.get_cart_item_count() == 1
    )

    # Step 7: Verify remaining product
    assert cart.get_cart_item_count() == 1

    assert cart.get_product_names() == [
        "Sauce Labs Bike Light"
    ]

    assert cart.get_product_prices() == [9.99]
