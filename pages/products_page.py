
from playwright.sync_api import expect


class ProductsPage:

    def __init__(self, page):
        self.page = page

        # Page locators
        self.page_title = page.locator(".title")
        self.product_items = page.locator(".inventory_item")
        self.product_names = page.locator(".inventory_item_name")
        self.product_prices = page.locator(".inventory_item_price")
        self.sort_dropdown = page.locator(".product_sort_container")

        # Shopping cart locator
        self.cart_icon = page.locator(".shopping_cart_link")

    # Verify Products page is displayed
    def verify_products_page(self):
        expect(self.page_title).to_have_text("Products")

    # Get all product names
    def get_product_names(self):
        return self.product_names.all_text_contents()

    # Get all product prices
    def get_product_prices(self):
        return self.product_prices.all_text_contents()

    # Get product count
    def get_product_count(self):
        return self.product_items.count()

    # Sort products
    def sort_products(self, option):
        self.sort_dropdown.select_option(option)

    # Add a product to shopping cart
    def add_product_to_cart(self, product_name):

        product = self.product_items.filter(
            has_text=product_name
        )

        product.locator("button").click()

    # Open shopping cart
    def open_cart(self):
        self.cart_icon.click()
