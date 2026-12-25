
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.selenium.base_page import BasePage


class CartPage(BasePage):

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")

    REMOVE_BACKPACK = (By.ID, "remove-sauce-labs-backpack")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")

    def wait_for_cart_items(self, expected_count=1):
        self.wait.until(
            lambda driver: len(
                driver.find_elements(*self.CART_ITEMS)
            ) == expected_count
        )

    def get_cart_item_count(self):
        return len(
            self.driver.find_elements(*self.CART_ITEMS)
        )

    def get_product_names(self):
        elements = self.driver.find_elements(*self.PRODUCT_NAMES)
        return [element.text for element in elements]

    def get_product_prices(self):
        elements = self.driver.find_elements(*self.PRODUCT_PRICES)

        return [
            float(element.text.replace("$", "").strip())
            for element in elements
        ]

    def remove_backpack(self):
        self.click(self.REMOVE_BACKPACK)

    def proceed_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON)

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_BUTTON)
