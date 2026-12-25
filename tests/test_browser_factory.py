
import pytest

from config.settings import BASE_URL


@pytest.mark.smoke
def test_browser_factory(browser_session):

    browser = browser_session

    # Playwright validation
    if hasattr(browser, "goto"):

        browser.goto(BASE_URL)

        assert browser.title() == "Swag Labs"

        assert browser.locator(
            "#user-name"
        ).is_visible()

    # Selenium validation
    else:

        from selenium.webdriver.common.by import By

        browser.get(BASE_URL)

        assert browser.title == "Swag Labs"

        username = browser.find_element(
            By.ID,
            "user-name"
        )

        assert username.is_displayed()

    print("Browser factory validation successful")
