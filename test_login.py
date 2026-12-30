import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

@pytest.mark.ui
@pytest.mark.smoke
def test_valid_login(app_page, base_url):
    login = LoginPage(app_page)
    login.open(base_url)
    login.login("standard_user", "secret_sauce")
    InventoryPage(app_page).assert_page_loaded()

@pytest.mark.ui
@pytest.mark.regression
def test_invalid_password_displays_error(app_page, base_url):
    login = LoginPage(app_page)
    login.open(base_url)
    login.login("standard_user", "incorrect_password")
    login.assert_login_error("Username and password do not match")
