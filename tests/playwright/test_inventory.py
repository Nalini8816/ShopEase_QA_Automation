
import pytest

from pages.playwright.login_page import LoginPage
from pages.playwright.inventory_page import InventoryPage


@pytest.mark.playwright
@pytest.mark.smoke
def test_inventory_product_count(playwright_page):

    login = LoginPage(playwright_page)

    login.open_application()

    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(playwright_page)

    assert inventory.get_product_count() == 6


@pytest.mark.playwright
@pytest.mark.regression
@pytest.mark.parametrize(
    "option,expected_order",
    [
        ("az", "ascending"),
        ("za", "descending")
    ]
)
def test_product_name_sorting(
    playwright_page,
    option,
    expected_order
):

    login = LoginPage(playwright_page)

    login.open_application()

    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(playwright_page)

    inventory.sort_products(option)

    actual_names = inventory.get_product_names()

    if expected_order == "ascending":

        assert actual_names == sorted(actual_names)

    else:

        assert actual_names == sorted(
            actual_names,
            reverse=True
        )


@pytest.mark.playwright
@pytest.mark.regression
def test_price_low_to_high(playwright_page):

    login = LoginPage(playwright_page)

    login.open_application()

    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(playwright_page)

    inventory.sort_products("lohi")

    actual_prices = inventory.get_product_prices()

    assert actual_prices == sorted(actual_prices)


@pytest.mark.playwright
@pytest.mark.smoke
def test_add_backpack_to_cart(playwright_page):

    login = LoginPage(playwright_page)

    login.open_application()

    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(playwright_page)

    inventory.add_backpack_to_cart()

    assert inventory.get_cart_count() == "1"
