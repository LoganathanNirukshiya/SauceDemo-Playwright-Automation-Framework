
from playwright.sync_api import expect
from pages.products_page import ProductsPage


def test_products_page_displayed(logged_in_page):

    products_page = ProductsPage(logged_in_page)

    products_page.verify_products_page()


def test_product_count(logged_in_page):

    products_page = ProductsPage(logged_in_page)

    assert products_page.get_product_count() == 6


def test_product_names_displayed(logged_in_page):

    products_page = ProductsPage(logged_in_page)

    product_names = products_page.get_product_names()

    assert len(product_names) == 6

    for name in product_names:
        assert name.strip() != ""


def test_product_prices_displayed(logged_in_page):

    products_page = ProductsPage(logged_in_page)

    product_prices = products_page.get_product_prices()

    assert len(product_prices) == 6

    for price in product_prices:
        assert price.startswith("$")


def test_sort_products_a_to_z(logged_in_page):

    products_page = ProductsPage(logged_in_page)

    products_page.sort_products("az")

    actual_names = products_page.get_product_names()

    expected_names = sorted(actual_names)

    assert actual_names == expected_names


def test_sort_products_z_to_a(logged_in_page):

    products_page = ProductsPage(logged_in_page)

    products_page.sort_products("za")

    actual_names = products_page.get_product_names()

    expected_names = sorted(actual_names, reverse=True)

    assert actual_names == expected_names


def test_sort_price_low_to_high(logged_in_page):

    products_page = ProductsPage(logged_in_page)

    products_page.sort_products("lohi")

    actual_prices = [
        float(price.replace("$", ""))
        for price in products_page.get_product_prices()
    ]

    assert actual_prices == sorted(actual_prices)


def test_sort_price_high_to_low(logged_in_page):

    products_page = ProductsPage(logged_in_page)

    products_page.sort_products("hilo")

    actual_prices = [
        float(price.replace("$", ""))
        for price in products_page.get_product_prices()
    ]

    assert actual_prices == sorted(actual_prices, reverse=True)
