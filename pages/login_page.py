from selenium.webdriver.common.by import By

from utils.logger import custom_logger
from utils.user_utils import UserActions
from utils.user_utils import UserAssertions
from utils.webdriver_utils import WebdriverUtils


class LoginPage:
    log = custom_logger()
    login = (By.XPATH, "//h2[contains(text(), 'Login')]")
    login_email = (By.XPATH, "//input[@data-qa='login-email']")
    login_password = (By.XPATH, "//input[@data-qa='login-password']")
    login_btn = (By.XPATH, "//button[@data-qa='login-button']")

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.user_actions = UserActions(self.driver)
        self.user_asserts = UserAssertions(self.driver, self.base_url)
        self.webdriver_utils = WebdriverUtils(self.driver)

    def is_login_visible(self):
        self.webdriver_utils.wait_for_element_visible(self.login)
        self.log.info("Checking if login page visible")
        assert "Login to your account" == self.driver.find_element(*self.login).text

    def enter_email(self, email):
        self.driver.find_element(*self.login_email).send_keys(email)

    def enter_password(self, password):
        self.driver.find_element(*self.login_password).send_keys(password)

    def click_login_btn(self):
        self.driver.find_element(*self.login_btn).click()

    def login_user(self, email, password):
        self.user_actions.navigate_to_signup()
        self.is_login_visible()
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_btn()

    def verify_login_success(self, user_data):
        self.log.info(f"Logging with {user_data['email']}")
        self.login_user(user_data["email"], user_data["password"])
        self.user_asserts.is_user_logged_in(user_data["first_name"], user_data["last_name"])
        self.log.info(f"Logged in successful with {user_data['email']}")

    def login_and_logout(self, user_data):
        self.verify_login_success(user_data)
        self.user_actions.logout_account()
        self.log.info(f"{user_data['email']} successfully logged out")

    def verify_login_failure(self, user_data):
        self.login_user(user_data["email"], user_data["password"])
        self.user_asserts.is_user_login_failed()
        self.log.warning(f"Logged in failed with {user_data['email']}")

    def login_and_delete_user(self, user_data):
        self.verify_login_success(user_data)
        self.user_actions.delete_account()
        self.user_asserts.is_account_deleted()
        self.log.info(f"User account {user_data['email']} is deleted")
        self.user_actions.click_continue_btn()


