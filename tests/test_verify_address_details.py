import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.payment_page import PaymentPage
from pages.product_page import ProductPage
from pages.signup_page import SignupPage
from utils.data_loader import load_json_file

test_sign_up_data = load_json_file("./testdata/user_signup_data.json")


@pytest.mark.usefixtures("setup")
class TestSignupAndVerifyAddress:
    added_products = {}

    @pytest.mark.parametrize("user_data", test_sign_up_data)
    def test_signup_and_verify_address(self, user_data):
        signup = SignupPage(self.driver, self.base_url)
        product = ProductPage(self.driver, self.base_url)
        cart = CartPage(self.driver, self.base_url)
        checkout = CheckoutPage(self.driver, self.base_url)
        payment = PaymentPage(self.driver, self.base_url)
        signup.signup_user(user_data)

        for i in range(1, 5):
            self.added_products[f"{i}"] = product.add_product_to_cart_and_continue(f"{i}")

        cart.navigate_to_cart()
        cart.verify_products_in_cart(self.added_products)
        cart.proceed_to_checkout()
        checkout.verify_user_address_details_and_delete_account(user_data["first_name"], user_data["last_name"])


