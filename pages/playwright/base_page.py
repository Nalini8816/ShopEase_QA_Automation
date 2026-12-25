
from playwright.sync_api import expect


class BasePage:

    def __init__(self, page):
        self.page = page

    def navigate(self, url):
        self.page.goto(url, wait_until="domcontentloaded")

    def click(self, locator):
        self.page.locator(locator).click()

    def enter_text(self, locator, value):
        self.page.locator(locator).fill(value)

    def get_text(self, locator):
        return self.page.locator(locator).inner_text()

    def is_visible(self, locator):
        return self.page.locator(locator).is_visible()

    def get_title(self):
        return self.page.title()

    def wait_for_element(self, locator):
        self.page.locator(locator).first.wait_for(
            state="visible"
        )

    def get_element_count(self, locator):
        elements = self.page.locator(locator)

        self.wait_for_element(locator)

        return elements.count()
