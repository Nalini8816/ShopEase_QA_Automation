
from core.selenium_driver import SeleniumDriver


def test_selenium_browser():

    browser = SeleniumDriver(
        browser="chrome",
        headless=False
    )

    driver = browser.start_browser()

    driver.get("https://www.saucedemo.com/")

    print("Page title:", driver.title)

    assert "Swag Labs" in driver.title

    browser.close_browser()
