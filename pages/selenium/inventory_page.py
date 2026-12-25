
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.selenium.base_page import BasePage


class InventoryPage(BasePage):

    # Locators
    INVENTORY_ITEMS = (
        By.CSS_SELECTOR,
        ".inventory_item"
    )

    PRODUCT_NAMES = (
        By.CSS_SELECTOR,
        ".inventory_item_name"
    )

    PRODUCT_PRICES = (
        By.CSS_SELECTOR,
        ".inventory_item_price"
    )

    SORT_DROPDOWN = (
        By.CLASS_NAME,
        "product_sort_container"
    )

    CART_BADGE = (
        By.CSS_SELECTOR,
        ".shopping_cart_badge"
    )

    CART_LINK = (
        By.CLASS_NAME,
        "shopping_cart_link"
    )

    def __init__(self, driver):
        super().__init__(driver)

    # Get total product count
    def get_product_count(self):

        return len(
            self.driver.find_elements(*self.INVENTORY_ITEMS)
        )

    # Get all product names
    def get_product_names(self):

        elements = self.driver.find_elements(*self.PRODUCT_NAMES)

        return [element.text for element in elements]

    # Get all product prices
    def get_product_prices(self):

        elements = self.driver.find_elements(*self.PRODUCT_PRICES)

        return [
            float(element.text.replace("$", "").strip())
            for element in elements
        ]

    # Sort products
    def sort_products(self, option):

        dropdown = self.wait.until(
            lambda driver: driver.find_element(*self.SORT_DROPDOWN)
        )

        Select(dropdown).select_by_value(option)

    # Add any product using its name
    def add_product_to_cart(self, product_name):

        product_slug = product_name.lower().replace(" ", "-")

        locator = (
            By.CSS_SELECTOR,
            f'[data-test="add-to-cart-{product_slug}"]'
        )

        self.click(locator)

    def add_backpack_to_cart(self):

        self.add_product_to_cart("Sauce Labs Backpack")

    def add_bike_light_to_cart(self):

        self.add_product_to_cart("Sauce Labs Bike Light")

    # Get cart badge count
    def get_cart_count(self):

        return self.get_text(self.CART_BADGE)

    # Open shopping cart
    def open_cart(self):

        self.click(self.CART_LINK)
