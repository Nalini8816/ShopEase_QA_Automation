
from selenium.webdriver.common.by import By

from pages.selenium.base_page import BasePage
from config.settings import BASE_URL


class LoginPage(BasePage):

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    INVENTORY_CONTAINER = (
    By.CSS_SELECTOR,
    '[data-test="inventory-container"]'
)

    def __init__(self, driver):

        super().__init__(driver)

    def open_application(self):

        self.navigate(BASE_URL)

    def login(self, username, password):

        self.enter_text(self.USERNAME, username)

        self.enter_text(self.PASSWORD, password)

        self.click(self.LOGIN_BUTTON)

    def get_error_message(self):

        return self.get_text(self.ERROR_MESSAGE)

    def is_login_successful(self):

        return self.is_visible(self.INVENTORY_CONTAINER)

    def is_error_displayed(self):

        return self.is_visible(self.ERROR_MESSAGE)
