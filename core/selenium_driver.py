
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.common.exceptions import WebDriverException


class SeleniumDriver:

    def __init__(self, browser="chrome", headless=False):

        self.browser = browser.lower()
        self.headless = headless
        self.driver = None

    def start_browser(self):

        if self.browser == "chrome":

            options = ChromeOptions()

            # Apply these options in both headed and headless modes
            options.add_argument("--start-maximized")
            options.add_argument("--disable-extensions")

            if self.headless:
                options.add_argument("--headless=new")

            self.driver = webdriver.Chrome(options=options)

        elif self.browser == "firefox":

            options = FirefoxOptions()

            if self.headless:
                options.add_argument("-headless")

            self.driver = webdriver.Firefox(options=options)

        elif self.browser == "edge":

            options = EdgeOptions()

            if self.headless:
                options.add_argument("--headless=new")

            self.driver = webdriver.Edge(options=options)

        else:
            raise ValueError(
                f"Unsupported Selenium browser: {self.browser}"
            )

        return self.driver

    def close_browser(self):

        if self.driver:

            try:
                self.driver.quit()

            except WebDriverException:
                # Browser may already have disconnected.
                pass

            finally:
                self.driver = None
