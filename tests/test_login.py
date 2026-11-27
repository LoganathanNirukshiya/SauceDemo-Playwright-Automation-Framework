
from pages.login_page import LoginPage


def test_valid_login(page):

    login = LoginPage(page)

    login.navigate()

    login.enter_username("standard_user")
    login.enter_password("secret_sauce")

    login.click_login()

    assert "inventory.html" in page.url


def test_invalid_password(page):

    login = LoginPage(page)

    login.navigate()

    login.enter_username("standard_user")
    login.enter_password("wrong_password")

    login.click_login()

    assert login.error_message.is_visible()


def test_locked_user(page):

    login = LoginPage(page)

    login.navigate()

    login.enter_username("locked_out_user")
    login.enter_password("secret_sauce")

    login.click_login()

    assert login.error_message.is_visible()

