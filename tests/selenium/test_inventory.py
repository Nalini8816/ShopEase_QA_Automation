
import pytest

from pages.selenium.login_page import LoginPage
from pages.selenium.inventory_page import InventoryPage


@pytest.mark.selenium
@pytest.mark.smoke
def test_inventory_product_count(selenium_driver):

    login = LoginPage(selenium_driver)

    login.open_application()

    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(selenium_driver)

    assert inventory.get_product_count() == 6


@pytest.mark.selenium
@pytest.mark.regression
@pytest.mark.parametrize(
    "option,expected_order",
    [
        ("az", "ascending"),
        ("za", "descending")
    ]
)
def test_product_name_sorting(
    selenium_driver,
    option,
    expected_order
):

    login = LoginPage(selenium_driver)

    login.open_application()

    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(selenium_driver)

    inventory.sort_products(option)

    actual_names = inventory.get_product_names()

    if expected_order == "ascending":

        assert actual_names == sorted(actual_names)

    else:

        assert actual_names == sorted(
            actual_names,
            reverse=True
        )


@pytest.mark.selenium
@pytest.mark.regression
def test_price_low_to_high(selenium_driver):

    login = LoginPage(selenium_driver)

    login.open_application()

    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(selenium_driver)

    inventory.sort_products("lohi")

    actual_prices = inventory.get_product_prices()

    assert actual_prices == sorted(actual_prices)


@pytest.mark.selenium
@pytest.mark.smoke
def test_add_backpack_to_cart(selenium_driver):

    login = LoginPage(selenium_driver)

    login.open_application()

    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(selenium_driver)

    inventory.add_backpack_to_cart()

    assert inventory.get_cart_count() == "1"
