
from playwright.sync_api import expect

from pages.playwright.base_page import BasePage


class CartPage(BasePage):

    # Locators
    CART_ITEMS = ".cart_item"
    PRODUCT_NAMES = ".inventory_item_name"
    PRODUCT_PRICES = ".inventory_item_price"

    REMOVE_BACKPACK = "#remove-sauce-labs-backpack"
    REMOVE_BIKE_LIGHT = "#remove-sauce-labs-bike-light"

    CHECKOUT_BUTTON = "#checkout"
    CONTINUE_SHOPPING_BUTTON = "#continue-shopping"

    # Wait for the expected number of cart items
    def wait_for_cart_items(self, expected_count=1):
        expect(
            self.page.locator(self.CART_ITEMS)
        ).to_have_count(
            expected_count,
            timeout=10000
        )

    # Return the current number of cart items
    def get_cart_item_count(self):
        return self.page.locator(self.CART_ITEMS).count()

    # Return all product names
    def get_product_names(self):
        return self.page.locator(
            self.PRODUCT_NAMES
        ).all_text_contents()

    # Return all product prices
    def get_product_prices(self):
        prices = self.page.locator(
            self.PRODUCT_PRICES
        ).all_text_contents()

        return [
            float(price.replace("$", "").strip())
            for price in prices
        ]

    # Remove products
    def remove_backpack(self):
        self.click(self.REMOVE_BACKPACK)

    def remove_bike_light(self):
        self.click(self.REMOVE_BIKE_LIGHT)

    # Navigation actions
    def proceed_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON)

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_BUTTON)

    # Debugging information
    def debug_cart_dom(self):
        print("\n========== CART DEBUG ==========")
        print("Current URL:", self.page.url)
        print("Cart item count:", self.get_cart_item_count())
        print("Product names:", self.get_product_names())
        print("Product prices:", self.get_product_prices())
        print("================================")
