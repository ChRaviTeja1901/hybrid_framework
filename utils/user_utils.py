from selenium.webdriver.common.by import By

from utils.webdriver_utils import WebdriverUtils


class UserActions:
    delete_acc = (By.XPATH, "//a[contains(text(), 'Delete Account')]")
    logout = (By.XPATH, "//a[contains(text(), 'Logout')]")
    signup_or_login_lnk = (By.XPATH, "//a[contains(text(), 'Signup')]")
    continue_btn = (By.XPATH, "//a[@data-qa='continue-button']")
    home = (By.XPATH, "//a[contains(text(), 'Home')]")

    def __init__(self, driver):
        self.driver = driver

    def delete_account(self):
        self.driver.find_element(*self.delete_acc).click()

    def logout_account(self):
        self.driver.find_element(*self.logout).click()

    def navigate_to_signup(self):
        self.driver.find_element(*self.signup_or_login_lnk).click()

    def click_continue_btn(self):
        self.driver.find_element(*self.continue_btn).click()

    def naviagte_to_home(self):
        self.driver.find_element(*self.home).click()


class UserAssertions:
    logged_in = (By.XPATH, "//a[contains(text(), 'Logged in as')]")
    acc_deleted = (By.XPATH, "//b[contains(text(), 'Account Deleted')]")
    login_failed = (By.XPATH, "//p[contains(text(), 'incorrect')]")

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.webdriver_utils = WebdriverUtils(self.driver)

    def is_home_page(self):
        current_url = self.driver.current_url
        assert current_url == self.base_url

    def is_cart_page(self):
        current_url = self.driver.current_url
        assert current_url == self.base_url + "view_cart"

    def is_user_logged_in(self, first_name, last_name):
        self.webdriver_utils.wait_for_element_visible(self.logged_in)
        logged_in_ele_text = self.driver.find_element(*self.logged_in).text
        assert f"Logged in as {first_name} {last_name}" in logged_in_ele_text

    def is_user_login_failed(self):
        self.webdriver_utils.wait_for_element_visible(self.login_failed)
        assert "Your email or password is incorrect!" == self.driver.find_element(*self.login_failed).text

    def is_account_deleted(self):
        self.webdriver_utils.wait_for_element_visible(self.acc_deleted)
        assert "ACCOUNT DELETED!" == self.driver.find_element(*self.acc_deleted).text
