import pytest

from pages.login_page import LoginPage
from pages.shop_page import ShopPage


@pytest.fixture(scope="session", autouse=True)
def use_data_test_attribute(playwright):
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def login_page(page):
    login = LoginPage(page)
    login.open()
    return login


@pytest.fixture
def shop(login_page):
    login_page.login("standard_user")
    return ShopPage(login_page.page)
