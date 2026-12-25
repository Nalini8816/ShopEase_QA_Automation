
from playwright.sync_api import sync_playwright

class PlaywrightDriver:

    def __init__(self, browser="chromium", headless=False):

        self.browser_name = browser.lower()
        self.headless = headless

        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None

    def start_browser(self):

        self.playwright = sync_playwright().start()

        if self.browser_name == "chromium":
            browser_type = self.playwright.chromium

        elif self.browser_name == "firefox":
            browser_type = self.playwright.firefox

        elif self.browser_name == "webkit":
            browser_type = self.playwright.webkit

        else:
            raise ValueError(
                f"Unsupported Playwright browser: {self.browser_name}"
            )

        self.browser = browser_type.launch(
            headless=self.headless
        )

        self.context = self.browser.new_context()

        self.page = self.context.new_page()

        return self.page

    def close_browser(self):

        if self.context:
            self.context.close()
            self.context = None

        if self.browser:
            self.browser.close()
            self.browser = None

        if self.playwright:
            self.playwright.stop()
            self.playwright = None