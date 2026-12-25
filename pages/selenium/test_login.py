
import pytest

from pages.selenium.login_page import LoginPage


@pytest.mark.smoke
@pytest.mark.selenium
def test_valid_login(selenium_driver):

    login_page = LoginPage(selenium_driver)

    login_page.open_application()

    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    assert login_page.is_login_successful()

    assert "Swag Labs" in login_page.get_title()
