
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def page():

    with sync_playwright() as p:

        # Launch browser
        browser = p.chromium.launch(headless=False)

        # Create a new browser page
        page = browser.new_page()

        # Provide the page to test cases
        yield page

        # Close browser after test execution
        browser.close()
