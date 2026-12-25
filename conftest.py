import sys
import platform


import pytest
import allure
from pathlib import Path

from config.settings import CONFIG
from core.driver_factory import DriverFactory


def pytest_addoption(parser):

    parser.addoption(
        "--engine",
        action="store",
        default=None,
        help="Automation engine: selenium or playwright"
    )

    parser.addoption(
        "--browser",
        action="store",
        default=None,
        help="Browser selection"
    )

    parser.addoption(
        "--headless",
        action="store_true",
        default=None,
        help="Run browser in headless mode"
    )


@pytest.fixture
def browser_session(request):

    engine = (
        request.config.getoption("--engine")
        or CONFIG["execution"]["engine"]
    ).lower()

    if engine == "selenium":

        default_browser = CONFIG["selenium"]["browser"]

    elif engine == "playwright":

        default_browser = CONFIG["playwright"]["browser"]

    else:

        raise ValueError(
            f"Unsupported automation engine: {engine}"
        )

    browser_name = (
        request.config.getoption("--browser")
        or default_browser
    )

    headless_option = request.config.getoption("--headless")

    headless = (
        CONFIG["execution"]["headless"]
        if headless_option is None
        else headless_option
    )

    driver_manager = DriverFactory.create_driver(
        engine=engine,
        browser=browser_name,
        headless=headless
    )

    try:

        browser = driver_manager.start_browser()

        yield browser

    finally:

        driver_manager.close_browser()


@pytest.fixture
def selenium_driver(request, browser_session):

    engine = (
        request.config.getoption("--engine")
        or CONFIG["execution"]["engine"]
    ).lower()

    if engine != "selenium":
        pytest.fail("This test requires Selenium engine")

    return browser_session


@pytest.fixture
def playwright_page(request, browser_session):

    engine = (
        request.config.getoption("--engine")
        or CONFIG["execution"]["engine"]
    ).lower()

    if engine != "playwright":
        pytest.fail("This test requires Playwright engine")

    return browser_session


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Capture and attach a screenshot when a test fails.
    Supports Selenium WebDriver and Playwright Page.
    """

    outcome = yield
    report = outcome.get_result()

    # Capture screenshots only when the test execution fails.
    if report.when == "call" and report.failed:

        # Get the browser object from the active test fixtures.
        browser = item.funcargs.get("browser_session")

        if browser is None:
            return

        try:
            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(parents=True, exist_ok=True)

            safe_name = (
                item.nodeid
                .replace("/", "_")
                .replace("\\", "_")
                .replace("::", "_")
                .replace(":", "_")
            )

            screenshot_path = screenshot_dir / f"{safe_name}.png"

            # Selenium WebDriver screenshot
            if hasattr(browser, "get_screenshot_as_png"):
                screenshot_bytes = browser.get_screenshot_as_png()

            # Playwright Page screenshot
            elif hasattr(browser, "screenshot"):
                screenshot_bytes = browser.screenshot(full_page=True)

            else:
                return

            # Save screenshot in the project.
            screenshot_path.write_bytes(screenshot_bytes)

            # Attach screenshot to the Allure report.
            allure.attach(
                screenshot_bytes,
                name=f"{item.name}-failure",
                attachment_type=allure.attachment_type.PNG
            )

            print(f"\nFailure screenshot saved: {screenshot_path}")

        except Exception as error:
            print(f"\nScreenshot capture failed: {error}")



def pytest_sessionfinish(session, exitstatus):
    """
    Automatically generate Allure environment properties
    after every PyTest execution.

    Supports API-only, UI-only, and mixed test executions.
    """

    config = session.config

    # Identify API and UI tests from their requested fixtures.
    has_api_tests = any(
        "api_client" in item.fixturenames
        for item in session.items
    )

    has_ui_tests = any(
        "browser_session" in item.fixturenames
        for item in session.items
    )

    # Determine the automation engine.
    if has_api_tests and has_ui_tests:
        engine = "Mixed"

    elif has_api_tests:
        engine = "API"

    elif has_ui_tests:
        engine = (
            config.getoption("--engine")
            or CONFIG["execution"]["engine"]
        ).capitalize()

    else:
        engine = "Not Specified"

    # Determine the browser.
    if has_ui_tests:

        selected_engine = (
            config.getoption("--engine")
            or CONFIG["execution"]["engine"]
        ).lower()

        if selected_engine == "selenium":
            browser = (
                config.getoption("--browser")
                or CONFIG["selenium"]["browser"]
            )

        elif selected_engine == "playwright":
            browser = (
                config.getoption("--browser")
                or CONFIG["playwright"]["browser"]
            )

        else:
            browser = "Multiple"

    else:
        browser = "Not Applicable"

    # Create Allure results directory.
    results_dir = Path("reports/allure-results")
    results_dir.mkdir(parents=True, exist_ok=True)

    environment_content = f"""
Project=ShopEase QA Automation
Environment=QA
Python.Version={sys.version.split()[0]}
Test.Framework=PyTest
Automation.Engine={engine}
Browser={browser.capitalize()}
Operating.System={platform.system()} {platform.release()}
""".strip()

    environment_file = results_dir / "environment.properties"

    environment_file.write_text(
        environment_content,
        encoding="utf-8"
    )

    print(
        f"\nAllure environment file generated: {environment_file}"
    )



import pytest
from api.clients.api_client import APIClient


@pytest.fixture
def api_client():
    client = APIClient("https://dummyjson.com")

    yield client

    client.close()


def pytest_collection_modifyitems(items):
    """
    Automatically mark all API tests as regression tests.
    """

    for item in items:
        if "tests/api" in str(item.path).replace("\\", "/"):
            item.add_marker(pytest.mark.regression)
