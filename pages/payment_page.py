from selenium.webdriver.common.by import By

from utils.data_loader import load_debit_card_file
from utils.logger import custom_logger
from utils.user_utils import UserActions
from utils.user_utils import UserAssertions
from utils.webdriver_utils import WebdriverUtils


class PaymentPage:
    log = custom_logger()
    payment_section = (By.XPATH, "//h2[text()='Payment']")
    name_on_card = (By.XPATH, "//input[@data-qa='name-on-card']")
    card_number = (By.XPATH, "//input[@data-qa='card-number']")
    card_cvc = (By.XPATH, "//input[@data-qa='cvc']")
    card_exp_month = (By.XPATH, "//input[@data-qa='expiry-month']")
    card_exp_year = (By.XPATH, "//input[@data-qa='expiry-year']")
    payment = (By.XPATH, "//button[@data-qa='pay-button']")
    payment_success = (By.XPATH, "//div[contains(text(),'placed successfully')]//parent::div")
    order_confirm = (By.XPATH, "//p[contains(text(), 'confirmed')]")

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.user_actions = UserActions(self.driver)
        self.user_asserts = UserAssertions(self.driver, self.base_url)
        self.webdriver_utils = WebdriverUtils(self.driver)

    def is_payment_page(self):
        current_url = self.driver.current_url
        assert current_url == self.base_url + "payment"

    def get_debit_card_data(self):
        data = load_debit_card_file()
        return data

    def enter_name_on_card(self, name):
        self.driver.find_element(*self.name_on_card).send_keys(name)

    def enter_card_number(self, number):
        self.driver.find_element(*self.card_number).send_keys(number)

    def enter_card_expiry_date(self, exp_date):
        month, year = exp_date.split("/")
        self.driver.find_element(*self.card_exp_month).send_keys(month)
        self.driver.find_element(*self.card_exp_year).send_keys(year)


    def enter_cvc(self, cvc):
        self.driver.find_element(*self.card_cvc).send_keys(cvc)

    def click_pay_button(self):
        self.driver.find_element(*self.payment).click()

    def verify_order(self):
        # self.webdriver_utils.wait_for_element_visible(self.payment_success)
        # assert self.driver.find_element(*self.payment_success).is_displayed()
        # assert "placed successfully" in self.driver.page_source
        self.webdriver_utils.wait_for_element_visible(self.order_confirm)
        self.user_actions.click_continue_btn()
        self.user_asserts.is_home_page()

    def enter_card_details_and_confirm_payment(self):
        self.webdriver_utils.scroll_by_offset(self.driver.find_element(*self.payment_section))
        card_details = self.get_debit_card_data()
        self.enter_name_on_card(card_details["name_on_card"])
        self.enter_card_number(card_details["card_number"])
        self.enter_card_expiry_date(card_details["expiry_date"])
        self.enter_cvc(card_details["cvc"])
        self.log.info("Entered card details")
        self.click_pay_button()
        self.log.info("Payment in progress")
        self.verify_order()
        self.log.info("Payment done")
        self.log.info("Order confirmed")
        self.user_actions.logout_account()




