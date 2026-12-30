from playwright.sync_api import Page, expect

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.heading = page.locator(".title")
        self.backpack_add_button = page.get_by_test_id("add-to-cart-sauce-labs-backpack")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.sort_dropdown = page.get_by_test_id("product-sort-container")

    def assert_page_loaded(self):
        expect(self.heading).to_have_text("Products")

    def add_backpack(self):
        self.backpack_add_button.click()

    def assert_cart_count(self, expected_count: str):
        expect(self.cart_badge).to_have_text(expected_count)

    def sort_by_price_low_to_high(self):
        self.sort_dropdown.select_option("lohi")
