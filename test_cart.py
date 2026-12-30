import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

@pytest.mark.ui
@pytest.mark.smoke
def test_add_backpack_to_cart(app_page, base_url):
    LoginPage(app_page).login("standard_user", "secret_sauce")
    inventory = InventoryPage(app_page)
    inventory.assert_page_loaded()
    inventory.add_backpack()
    inventory.assert_cart_count("1")

@pytest.mark.ui
@pytest.mark.regression
def test_sort_products_by_price(app_page, base_url):
    LoginPage(app_page).login("standard_user", "secret_sauce")
    inventory = InventoryPage(app_page)
    inventory.assert_page_loaded()
    inventory.sort_by_price_low_to_high()
    assert inventory.sort_dropdown.input_value() == "lohi"
