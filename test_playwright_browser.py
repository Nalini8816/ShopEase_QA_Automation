
from core.playwright_driver import PlaywrightDriver

def test_playwright_browser():

    browser = PlaywrightDriver(
        browser="chromium",
        headless=False
    )

    try:

        page = browser.start_browser()

        page.goto("https://www.saucedemo.com/")

        print("Page title:", page.title())

        assert page.title() == "Swag Labs"

        assert page.locator("#user-name").is_visible()

        print("Playwright browser test successful")

    finally:

        browser.close_browser()