
from core.selenium_driver import SeleniumDriver

browser = SeleniumDriver(
    browser="chrome",
    headless=False
)

try:

    driver = browser.start_browser()

    driver.get("https://www.saucedemo.com/")

    print("Title:", driver.title)

    driver.find_element("id", "user-name").send_keys(
        "standard_user"
    )

    driver.find_element("id", "password").send_keys(
        "secret_sauce"
    )

    driver.find_element("id", "login-button").click()

    print("Current URL:", driver.current_url)

    print("Session ID:", driver.session_id)

    print("Browser session is active")

finally:

    browser.close_browser()
