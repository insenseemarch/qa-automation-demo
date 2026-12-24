import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui


def test_add_and_remove_item(shop):
    shop.add_backpack()
    expect(shop.cart_badge).to_have_text("1")
    shop.remove_backpack()
    expect(shop.cart_badge).to_have_count(0)

def test_remove_item_from_cart_page(shop):
    shop.add_backpack()
    shop.open_cart()
    expect(shop.cart_items).to_have_count(1)
    shop.remove_backpack()
    expect(shop.cart_items).to_have_count(0)
    expect(shop.cart_badge).to_have_count(0)

def test_remove_2_item_from_cart_page(shop):
    shop.add_backpack()
    shop.add_bike_light()
    expect(shop.cart_badge).to_have_text("2")
    shop.open_cart()
    expect(shop.cart_items).to_have_count(2)
    shop.remove_backpack()
    expect(shop.cart_items).to_have_count(1)
    expect(shop.cart_items).to_contain_text("Bike Light")
    expect(shop.cart_badge).to_have_count(1)

def test_sort_price_low_to_high(shop):
    shop.sort_by("lohi")
    prices = [float(text.lstrip("$")) for text in shop.prices.all_inner_texts()]
    assert prices and prices == sorted(prices)


def test_checkout_success(shop):
    shop.add_backpack()
    shop.go_to_checkout()
    shop.fill_customer("Test", "User", "700000")
    shop.finish()
    expect(shop.complete_header).to_have_text("Thank you for your order!")


def test_checkout_requires_postal_code(shop):
    shop.add_backpack()
    shop.go_to_checkout()
    shop.fill_customer("Test", "User", "")
    expect(shop.error).to_contain_text("Postal Code is required")
