import pytest

from pages.login_page import LoginPage
from pages.signup_page import SignupPage
from utils.data_loader import load_json_file

test_sign_up_data = load_json_file("./testdata/user_signup_data.json")
test_sign_in_data = load_json_file("./testdata/user_signin_data.json")


@pytest.mark.usefixtures("setup")
class TestLogin:

    @pytest.mark.parametrize("user_data", test_sign_up_data)
    def test_login_and_delete(self, user_data):
        signup = SignupPage(self.driver, self.base_url)
        signup.signup_user_and_logout(user_data)
        login = LoginPage(self.driver, self.base_url)
        login.login_and_delete_user(user_data)

    @pytest.mark.parametrize("user_data", test_sign_in_data)
    def test_login_and_logout(self, user_data):
        login = LoginPage(self.driver, self.base_url)
        login.login_and_logout(user_data)

    @pytest.mark.parametrize("user_data", test_sign_up_data)
    def test_login_failure(self, user_data):
        login = LoginPage(self.driver, self.base_url)
        login.verify_login_failure(user_data)
