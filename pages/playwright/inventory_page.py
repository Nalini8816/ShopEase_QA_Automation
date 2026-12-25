
from pages.playwright.base_page import BasePage


class InventoryPage(BasePage):

    INVENTORY_ITEMS = ".inventory_item"
    PRODUCT_NAMES = ".inventory_item_name"
    PRODUCT_PRICES = ".inventory_item_price"
    SORT_DROPDOWN = ".product_sort_container"
    CART_BADGE = ".shopping_cart_badge"
    CART_LINK = ".shopping_cart_link"

    def get_product_count(self):

        return self.get_element_count(
            self.INVENTORY_ITEMS
        )

    def get_product_names(self):

        self.wait_for_element(self.PRODUCT_NAMES)

        return self.page.locator(
            self.PRODUCT_NAMES
        ).all_text_contents()

    def get_product_prices(self):

        self.wait_for_element(self.PRODUCT_PRICES)

        prices = self.page.locator(
            self.PRODUCT_PRICES
        ).all_text_contents()

        return [
            float(price.replace("$", "").strip())
            for price in prices
        ]

    def sort_products(self, option):

        self.page.locator(
            self.SORT_DROPDOWN
        ).select_option(option)

    def add_product_to_cart(self, product_name):

        product_slug = product_name.lower().replace(" ", "-")

        add_button = (
            f'[data-test="add-to-cart-{product_slug}"]'
        )

        self.page.locator(add_button).click()

    def add_backpack_to_cart(self):

        self.add_product_to_cart("Sauce Labs Backpack")

    def add_bike_light_to_cart(self):

        self.add_product_to_cart("Sauce Labs Bike Light")

    def get_cart_count(self):

        self.wait_for_element(self.CART_BADGE)

        return self.page.locator(
            self.CART_BADGE
        ).inner_text()

    def open_cart(self):

        self.page.locator(
            self.CART_LINK
        ).click()
