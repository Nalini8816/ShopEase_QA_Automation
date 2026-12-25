
import pytest

from pages.playwright.login_page import LoginPage


@pytest.mark.smoke
@pytest.mark.playwright
def test_valid_login(playwright_page):

    login_page = LoginPage(playwright_page)

    login_page.open_application()

    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    assert login_page.is_login_successful()

    assert "Swag Labs" in login_page.get_title()
