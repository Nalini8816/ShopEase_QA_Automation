
from playwright.sync_api import expect

from pages.playwright.base_page import BasePage
from config.settings import BASE_URL


class LoginPage(BasePage):

    # Locators
    USERNAME = "#user-name"
    PASSWORD = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = "[data-test='error']"
    INVENTORY_CONTAINER = '[data-test="inventory-container"]'

    def __init__(self, page):
        super().__init__(page)

    def open_application(self):
        self.navigate(BASE_URL)

    def login(self, username, password):
        self.enter_text(self.USERNAME, username)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

    def is_login_successful(self):
        try:
            expect(
                self.page.locator(self.INVENTORY_CONTAINER)
            ).to_be_visible(timeout=10000)

            return True

        except AssertionError:
            return False

    def is_error_displayed(self):
        return self.is_visible(self.ERROR_MESSAGE)
