
import pytest
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage


@pytest.fixture
def page():

    with sync_playwright() as p:

        # Launch browser in visible mode with slow motion
        browser = p.chromium.launch(
            headless=False,
            slow_mo=1000  # 1 second delay between browser actions
        )

        # Create browser page
        page = browser.new_page()

        # Set default timeout
        page.set_default_timeout(10000)

        yield page

        # Wait before closing browser
        page.wait_for_timeout(3000)

        browser.close()


@pytest.fixture
def logged_in_page(page):

    # Initialize Login Page
    login_page = LoginPage(page)

    # Navigate to SauceDemo
    login_page.navigate()

    # Enter valid credentials
    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")

    # Click login
    login_page.click_login()

    yield page
