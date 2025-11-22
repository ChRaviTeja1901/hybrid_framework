import pytest
from pages.cart_page import CartPage
from pages.product_page import ProductPage


@pytest.mark.usefixtures("setup")
class TestProduct:
    added_products = {}

    def test_add_product_to_cart(self):
        product = ProductPage(self.driver, self.base_url)
        cart = CartPage(self.driver, self.base_url)
        product.navigate_to_products()
        self.added_products["1"] = product.add_product_to_cart("1")
        product.click_continue_btn()
        self.added_products["2"] = product.add_product_to_cart("2")
        product.navigate_to_view_cart()
        cart.verify_products_in_cart(self.added_products)

    def test_add_product_custom_quantity(self):
        product = ProductPage(self.driver, self.base_url)
        cart = CartPage(self.driver, self.base_url)
        self.added_products["3"] = product.add_product_to_cart_with_custom_quantity("3", "4")
        cart.navigate_to_cart()
        cart.verify_products_in_cart(self.added_products)



