
from playwright.sync_api import expect


class CartPage:

    def __init__(self, page):
        self.page = page

        # Locators
        self.cart_icon = page.locator(".shopping_cart_link")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_items = page.locator(".cart_item")
        self.cart_item_names = page.locator(".inventory_item_name")
        self.cart_item_prices = page.locator(".inventory_item_price")
        self.continue_shopping_button = page.locator("#continue-shopping")
        self.checkout_button = page.locator("#checkout")

    # Open shopping cart
    def open_cart(self):
        self.cart_icon.click()

    # Get cart item count
    def get_cart_item_count(self):
        if self.cart_badge.count() == 0:
            return 0

        return int(self.cart_badge.inner_text())

    # Get cart product names
    def get_cart_product_names(self):
        return self.cart_item_names.all_text_contents()

    # Get cart product prices
    def get_cart_product_prices(self):
        return self.cart_item_prices.all_text_contents()

    # Remove product by name
    def remove_product(self, product_name):
        product = self.page.locator(".cart_item").filter(
            has_text=product_name
        )

        product.locator("button").click()

    # Continue shopping
    def continue_shopping(self):
        self.continue_shopping_button.click()

    # Proceed to checkout
    def proceed_to_checkout(self):
        self.checkout_button.click()
