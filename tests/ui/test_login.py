import re

import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui


def test_login_success(login_page):
    login_page.login("standard_user")
    expect(login_page.page).to_have_url(re.compile(r"inventory\.html"))


@pytest.mark.parametrize(
    "username, password, message",
    [
        ("locked_out_user", "secret_sauce", "locked out"),
        ("standard_user", "wrong_password", "do not match"),
        ("", "secret_sauce", "Username is required"),
        ("locked_out_user ", "secret_sauce", "Username is required") # On purpose, to test the trim of the username field
    ],
)
def test_login_rejected(login_page, username, password, message):
    login_page.login(username, password)
    expect(login_page.error).to_contain_text(message)
