
from pages.selenium.login_page import LoginPage
from pages.selenium.inventory_page import InventoryPage
from pages.selenium.cart_page import CartPage


def test_continue_shopping(selenium_driver):

    # Step 1: Login
    login = LoginPage(selenium_driver)
    login.open_application()
    login.login("standard_user", "secret_sauce")

    # Step 2: Add backpack
    inventory = InventoryPage(selenium_driver)
    inventory.add_backpack_to_cart()

    # Step 3: Open cart
    inventory.open_cart()

    # Step 4: Wait for cart item to appear
    cart = CartPage(selenium_driver)
    cart.wait_for_cart_items(expected_count=1)

    # Step 5: Verify cart
    assert cart.get_cart_item_count() == 1

    # Step 6: Continue shopping
    cart.continue_shopping()

    # Step 7: Wait for inventory page
    cart.wait.until(
        lambda driver: "inventory.html" in driver.current_url
    )

    # Step 8: Verify inventory page
    assert "inventory.html" in selenium_driver.current_url
    assert inventory.get_product_count() == 6
    assert inventory.get_cart_count() == "1"
