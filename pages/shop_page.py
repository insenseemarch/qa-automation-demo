class ShopPage:
    def __init__(self, page):
        self.page = page
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")
        self.prices = page.get_by_test_id("inventory-item-price")
        self.complete_header = page.get_by_test_id("complete-header")
        self.error = page.get_by_test_id("error")
        self.cart_items = page.get_by_test_id("inventory-item")

    def add_backpack(self):
        self.page.get_by_test_id("add-to-cart-sauce-labs-backpack").click()

    def add_bike_light(self):
        self.page.get_by_test_id("add-to-cart-sauce-labs-bike-light").click()

    def remove_backpack(self):
        self.page.get_by_test_id("remove-sauce-labs-backpack").click()

    def remove_bike_light(self):
        self.page.get_by_test_id("remove-sauce-labs-bike-light").click()

    def sort_by(self, value):
        self.page.get_by_test_id("product-sort-container").select_option(value)

    def go_to_checkout(self):
        self.page.get_by_test_id("shopping-cart-link").click()
        self.page.get_by_test_id("checkout").click()

    def fill_customer(self, first, last, postal_code):
        self.page.get_by_test_id("firstName").fill(first)
        self.page.get_by_test_id("lastName").fill(last)
        self.page.get_by_test_id("postalCode").fill(postal_code)
        self.page.get_by_test_id("continue").click()

    def finish(self):
        self.page.get_by_test_id("finish").click()
    
    def open_cart(self):
        self.page.get_by_test_id("shopping-cart-link").click()
