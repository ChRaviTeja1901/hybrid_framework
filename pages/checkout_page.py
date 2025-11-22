from selenium.webdriver.common.by import By

from utils.data_loader import get_user_data_by_username
from utils.logger import custom_logger
from utils.user_utils import UserActions
from utils.user_utils import UserAssertions
from utils.webdriver_utils import WebdriverUtils


class CheckoutPage:
    log = custom_logger()
    dlvry_add_full_name = (By.XPATH, "//ul[contains(@id, 'delivery')]//li[contains(@class, 'firstname')]")
    dlvry_add_company = (By.XPATH, "//ul[contains(@id, 'delivery')]//li[contains(@class, 'address1')][1]")
    dlvry_add_address1 = (By.XPATH, "//ul[contains(@id, 'delivery')]//li[contains(@class, 'address1')][2]")
    dlvry_add_address2 = (By.XPATH, "//ul[contains(@id, 'delivery')]//li[contains(@class, 'address1')][3]")
    dlvry_add_city_state_zip = (By.XPATH, "//ul[contains(@id, 'delivery')]//li[contains(@class, 'postcode')]")
    dlvry_add_country = (By.XPATH, "//ul[contains(@id, 'delivery')]//li[contains(@class, 'country')]")
    dlvry_add_phone = (By.XPATH, "//ul[contains(@id, 'delivery')]//li[contains(@class, 'phone')]")

    comment = (By.XPATH, "//textarea[@name='message']")
    check_out = (By.XPATH, "//a[contains(@class, 'check_out')]")

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.user_actions = UserActions(self.driver)
        self.user_asserts = UserAssertions(self.driver, self.base_url)
        self.webdriver_utils = WebdriverUtils(self.driver)
        self.delivery_or_invoice = "delivery"

    def fullname_xpath(self):
        return By.XPATH, f"//ul[contains(@id, '{self.delivery_or_invoice}')]//li[contains(@class, 'firstname')]"

    def company_xpath(self):
        return By.XPATH, f"//ul[contains(@id, '{self.delivery_or_invoice}')]//li[contains(@class, 'address1')][1]"

    def address1_xpath(self):
        return By.XPATH, f"//ul[contains(@id, '{self.delivery_or_invoice}')]//li[contains(@class, 'address1')][2]"

    def address2_xpath(self):
        return By.XPATH, f"//ul[contains(@id, '{self.delivery_or_invoice}')]//li[contains(@class, 'address1')][3]"

    def city_state_zip_xpath(self):
        return By.XPATH, f"//ul[contains(@id, '{self.delivery_or_invoice}')]//li[contains(@class, 'postcode')]"

    def country_xpath(self):
        return By.XPATH, f"//ul[contains(@id, '{self.delivery_or_invoice}')]//li[contains(@class, 'country')]"

    def phone_xpath(self):
        return By.XPATH, f"//ul[contains(@id, '{self.delivery_or_invoice}')]//li[contains(@class, 'phone')]"

    def verify_full_name(self, gender, first_name, last_name):
        assert f"{gender}. {first_name} {last_name}" == self.driver.find_element(*self.fullname_xpath()).text

    def verify_company(self, company):
        assert company == self.driver.find_element(*self.company_xpath()).text

    def verify_address1(self, street, po_box):
        assert f"{street}, {po_box}" == self.driver.find_element(*self.address1_xpath()).text

    def verify_address2(self, street_area):
        assert street_area == self.driver.find_element(*self.address2_xpath()).text

    def verify_city_state_zip(self, city, state, zipcode):
        assert f"{city} {state} {zipcode}" == self.driver.find_element(*self.city_state_zip_xpath()).text

    def verify_country(self, country):
        assert country == self.driver.find_element(*self.country_xpath()).text

    def verify_phone(self, mobile_number):
        assert mobile_number == self.driver.find_element(*self.phone_xpath()).text

    def verify_user_delivery_address_details(self, first_name, last_name):
        self.log.info("Verifying user delivery address details")
        self.delivery_or_invoice = "delivery"
        user_data = get_user_data_by_username(first_name, last_name)
        self.verify_full_name(user_data["gender"], user_data["first_name"], user_data["last_name"])
        self.verify_company(user_data["company"])
        self.verify_address1(user_data["street"], user_data["po_box"])
        self.verify_address2(user_data["street_area"])
        self.verify_city_state_zip(user_data["city"], user_data["state"], user_data["zipcode"])
        self.verify_country(user_data["country"])
        self.verify_phone(user_data["mobile_number"])
        self.log.info("Successfully verified user delivery address details")

    def verify_user_invoice_address_details(self, first_name, last_name):
        self.log.info("Verifying user invoice address details")
        self.delivery_or_invoice = "invoice"
        user_data = get_user_data_by_username(first_name, last_name)
        self.verify_full_name(user_data["gender"], user_data["first_name"], user_data["last_name"])
        self.verify_company(user_data["company"])
        self.verify_address1(user_data["street"], user_data["po_box"])
        self.verify_address2(user_data["street_area"])
        self.verify_city_state_zip(user_data["city"], user_data["state"], user_data["zipcode"])
        self.verify_country(user_data["country"])
        self.verify_phone(user_data["mobile_number"])
        self.log.info("Successfully verified invoice address details")

    def enter_comment(self):
        self.driver.find_element(*self.comment).send_keys("Drop at door step")

    def click_checkout_button(self):
        self.driver.find_element(*self.check_out).click()
        self.log.info("Continue to checkout")

    def verify_checkout_and_proceed(self, first_name, last_name):
        self.verify_user_delivery_address_details(first_name, last_name)
        self.enter_comment()
        self.click_checkout_button()

    def verify_user_address_details_and_delete_account(self, first_name, last_name):
        self.verify_user_delivery_address_details(first_name, last_name)
        self.verify_user_invoice_address_details(first_name, last_name)
        self.user_actions.delete_account()
        self.user_asserts.is_account_deleted()
        self.user_actions.click_continue_btn()

