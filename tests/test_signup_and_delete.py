import pytest
from pages.signup_page import SignupPage
from utils.data_loader import load_json_file

test_signup_data = load_json_file("./testdata/user_signup_data.json")


@pytest.mark.usefixtures("setup")
class TestSignupAndDelete:

    @pytest.mark.parametrize("user_data", test_signup_data)
    def test_signup_and_delete(self, user_data):
        signup = SignupPage(self.driver, self.base_url)
        signup.signup_user_and_delete_account(user_data)