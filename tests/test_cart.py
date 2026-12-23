
from playwright.sync_api import expect
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


def test_add_single_product_to_cart(logged_in_page):

    products_page = ProductsPage(logged_in_page)
    products_page.add_product_to_cart("Sauce Labs Backpack")

    cart_page = CartPage(logged_in_page)

    assert cart_page.get_cart_item_count() == 1


def test_add_multiple_products_to_cart(logged_in_page):

    products_page = ProductsPage(logged_in_page)

    products_page.add_product_to_cart("Sauce Labs Backpack")
    products_page.add_product_to_cart("Sauce Labs Bike Light")

    cart_page = CartPage(logged_in_page)

    assert cart_page.get_cart_item_count() == 2


def test_open_shopping_cart(logged_in_page):

    products_page = ProductsPage(logged_in_page)
    products_page.open_cart()

    expect(logged_in_page).to_have_url(
        "https://www.saucedemo.com/cart.html"
    )


def test_verify_cart_contents(logged_in_page):

    products_page = ProductsPage(logged_in_page)

    products_page.add_product_to_cart("Sauce Labs Backpack")
    products_page.add_product_to_cart("Sauce Labs Bike Light")

    cart_page = CartPage(logged_in_page)
    cart_page.open_cart()

    cart_names = cart_page.get_cart_product_names()

    assert "Sauce Labs Backpack" in cart_names
    assert "Sauce Labs Bike Light" in cart_names


def test_remove_product_from_cart(logged_in_page):

    products_page = ProductsPage(logged_in_page)

    products_page.add_product_to_cart("Sauce Labs Backpack")
    products_page.add_product_to_cart("Sauce Labs Bike Light")

    cart_page = CartPage(logged_in_page)
    cart_page.open_cart()

    cart_page.remove_product("Sauce Labs Backpack")

    assert cart_page.get_cart_item_count() == 1

    assert "Sauce Labs Backpack" not in cart_page.get_cart_product_names()


def test_remove_all_products_from_cart(logged_in_page):

    products_page = ProductsPage(logged_in_page)

    products_page.add_product_to_cart("Sauce Labs Backpack")
    products_page.add_product_to_cart("Sauce Labs Bike Light")

    cart_page = CartPage(logged_in_page)
    cart_page.open_cart()

    cart_page.remove_product("Sauce Labs Backpack")
    cart_page.remove_product("Sauce Labs Bike Light")

    assert cart_page.get_cart_item_count() == 0
    assert cart_page.get_cart_product_names() == []


def test_continue_shopping(logged_in_page):

    products_page = ProductsPage(logged_in_page)
    products_page.open_cart()

    cart_page = CartPage(logged_in_page)
    cart_page.continue_shopping()

    expect(logged_in_page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )
