
import pytest

from pages.playwright.login_page import LoginPage
from utilities.data_reader import get_login_users


@pytest.mark.playwright
@pytest.mark.smoke
@pytest.mark.parametrize(
    "user",
    get_login_users(),
    ids=lambda user: user["test_id"]
)
def test_login_scenarios(playwright_page, user):

    login_page = LoginPage(playwright_page)

    login_page.open_application()

    login_page.login(
        user["username"],
        user["password"]
    )

    if user["expected_status"] == "success":

        assert login_page.is_login_successful()

    else:

        assert login_page.is_error_displayed()

        actual_error = login_page.get_error_message()

        assert actual_error == user["expected_error"]
