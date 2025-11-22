import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.login_page import LoginPage
from pages.payment_page import PaymentPage
from pages.product_page import ProductPage
from utils.data_loader import load_json_file
from utils.user_utils import UserActions

test_sign_in_data = load_json_file("./testdata/user_signin_data.json")


@pytest.mark.usefixtures("setup")
class TestLoginAndPlaceOrder:
    added_products = {}

    @pytest.mark.parametrize("user_data", test_sign_in_data)
    def test_login_and_place_order(self, user_data):
        login = LoginPage(self.driver, self.base_url)
        product = ProductPage(self.driver, self.base_url)
        cart = CartPage(self.driver, self.base_url)
        checkout = CheckoutPage(self.driver, self.base_url)
        payment = PaymentPage(self.driver, self.base_url)
        login.verify_login_success(user_data)

        for i in range(1, 11):
            self.added_products[f"{i}"] = product.add_product_to_cart_and_continue(f"{i}")

        cart.navigate_to_cart()
        cart.verify_products_in_cart(self.added_products)
        cart.proceed_to_checkout()
        checkout.verify_checkout_and_proceed(user_data["first_name"], user_data["last_name"])
        payment.enter_card_details_and_confirm_payment()

