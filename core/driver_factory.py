
from core.selenium_driver import SeleniumDriver
from core.playwright_driver import PlaywrightDriver


class DriverFactory:

    @staticmethod
    def create_driver(engine, browser, headless=False):

        engine = engine.lower()

        if engine == "selenium":

            return SeleniumDriver(
                browser=browser,
                headless=headless
            )

        elif engine == "playwright":

            return PlaywrightDriver(
                browser=browser,
                headless=headless
            )

        else:

            raise ValueError(
                f"Unsupported automation engine: {engine}"
            )
