from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from utils.logger import custom_logger
from utils.user_utils import UserActions
from utils.user_utils import UserAssertions
from utils.webdriver_utils import WebdriverUtils


class SignupPage:
    signup_btn = (By.XPATH, "//button[@data-qa='signup-button']")
    signup_name = (By.XPATH, "//input[@data-qa='signup-name']")
    signup_email = (By.XPATH, "//input[@data-qa='signup-email']")
    account_info = (By.XPATH, "//b[contains(text(), 'Account Information')]")
    gender1 = (By.XPATH, "//input[@value = 'Mr']")
    gender2 = (By.XPATH, "//input[@value = 'Mrs']")
    password = (By.XPATH, "//input[@data-qa='password']")
    dob_day = (By.XPATH, "//select[@data-qa='days']")
    dob_month = (By.XPATH, "//select[@data-qa='months']")
    dob_year = (By.XPATH, "//select[@data-qa='years']")
    newsletter = (By.XPATH, "//input[@id='newsletter']")
    offers = (By.XPATH, "//input[@id='optin']")
    address_info = (By.XPATH, "//b[contains(text(), 'Address Information')]")
    first_name = (By.XPATH, "//input[@data-qa='first_name']")
    last_name = (By.XPATH, "//input[@data-qa='last_name']")
    company = (By.XPATH, "//input[@data-qa='company']")
    address = (By.XPATH, "//input[@data-qa='address']")
    address2 = (By.XPATH, "//input[@data-qa='address2']")
    country = (By.XPATH, "//select[@data-qa='country']")
    state = (By.XPATH, "//input[@data-qa='state']")
    city = (By.XPATH, "//input[@data-qa='city']")
    zipcode = (By.XPATH, "//input[@data-qa='zipcode']")
    mobile_no = (By.XPATH, "//input[@data-qa='mobile_number']")
    create_acc = (By.XPATH, "//button[@data-qa='create-account']")
    account_created = (By.XPATH, "//b[contains(text(), 'Account Created')]")
    log = custom_logger()

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.user_actions = UserActions(self.driver)
        self.user_asserts = UserAssertions(self.driver, self.base_url)
        self.webdriver_utils = WebdriverUtils(self.driver)

    def enter_signup_name(self, first_name, last_name):
        self.driver.find_element(*self.signup_name).send_keys(f"{first_name} {last_name}")

    def enter_signup_email(self, email):
        self.driver.find_element(*self.signup_email).send_keys(email)

    def click_signup_btn(self):
        self.driver.find_element(*self.signup_btn).click()

    def is_account_information_visible(self):
        self.webdriver_utils.wait_for_element_visible(self.account_info)
        assert "ENTER ACCOUNT INFORMATION" == self.driver.find_element(*self.account_info).text

    def select_gender_mr(self):
        self.driver.find_element(*self.gender1).click()

    def select_gender_mrs(self):
        self.driver.find_element(*self.gender2).click()

    def select_gender(self, gender):
        if gender.lower() == "mr":
            self.select_gender_mr()
        else:
            self.select_gender_mrs()

    def enter_password(self, password):
        self.driver.find_element(*self.password).send_keys(password)

    def select_dob_day(self, day):
        day_dropdown = self.driver.find_element(*self.dob_day)
        Select(day_dropdown).select_by_value(day)

    def select_dob_month(self, month):
        month_dropdown = self.driver.find_element(*self.dob_month)
        Select(month_dropdown).select_by_value(month)

    def select_dob_year(self, year):
        year_dropdown = self.driver.find_element(*self.dob_year)
        Select(year_dropdown).select_by_value(year)

    def select_date_of_birth(self, date_of_birth):
        day, month, year = date_of_birth.split("/")
        self.select_dob_day(day)
        self.select_dob_month(month)
        self.select_dob_year(year)

    def select_newsletter(self):
        self.driver.find_element(*self.newsletter).click()

    def select_offers(self):
        self.driver.find_element(*self.offers).click()

    def enter_first_name(self, first_name):
        self.driver.find_element(*self.first_name).send_keys(first_name)

    def enter_last_name(self, last_name):
        self.driver.find_element(*self.last_name).send_keys(last_name)

    def enter_company(self, company):
        self.driver.find_element(*self.company).send_keys(company)

    def enter_address(self, street, po_box):
        self.driver.find_element(*self.address).send_keys(f"{street}, {po_box}")

    def enter_address2(self, street_area):
        self.driver.find_element(*self.address2).send_keys(street_area)

    def enter_country(self, country):
        country_dropdown = self.driver.find_element(*self.country)
        Select(country_dropdown).select_by_value(country)

    def enter_state(self, state):
        state_element = self.driver.find_element(*self.state)
        self.webdriver_utils.scroll_by_offset(state_element)
        state_element.send_keys(state)

    def enter_city(self, city):
        self.driver.find_element(*self.city).send_keys(city)

    def enter_zipcode(self, zipcode):
        self.driver.find_element(*self.zipcode).send_keys(zipcode)

    def enter_mobile_number(self, mobile_number):
        self.driver.find_element(*self.mobile_no).send_keys(mobile_number)

    def click_create_account(self):
        self.driver.find_element(*self.create_acc).click()

    def is_account_created(self):
        self.webdriver_utils.wait_for_element_visible(self.account_created)
        assert "ACCOUNT CREATED!" == self.driver.find_element(*self.account_created).text

    def enter_account_info(self, gender, password, date_of_birth):
        self.is_account_information_visible()
        account_info_element = self.driver.find_element(*self.account_info)
        self.webdriver_utils.scroll_by_offset(account_info_element)
        self.select_gender(gender)
        self.enter_password(password)
        self.select_date_of_birth(date_of_birth)
        self.select_newsletter()
        self.select_offers()

    def enter_address_info(self, first_name, last_name, company, street, po_box, street_area, country, state, city, zipcode, mobile_number):
        address_info_element = self.driver.find_element(*self.address_info)
        self.webdriver_utils.scroll_by_offset(address_info_element)
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_company(company)
        self.enter_address(street, po_box)
        self.enter_address2(street_area)
        self.enter_country(country)
        self.enter_state(state)
        self.enter_city(city)
        self.enter_zipcode(zipcode)
        self.enter_mobile_number(mobile_number)

    def submit_signup_form(self, first_name, last_name, email):
        self.user_asserts.is_home_page()
        self.user_actions.navigate_to_signup()
        self.enter_signup_name(first_name, last_name)
        self.enter_signup_email(email)
        self.click_signup_btn()

    def enter_user_details(self, user_data):
        self.submit_signup_form(user_data["first_name"], user_data["last_name"], user_data["email"])
        self.enter_account_info(user_data["gender"], user_data["password"], user_data["date_of_birth"])
        self.enter_address_info(user_data["first_name"], user_data["last_name"], user_data["company"], user_data["street"], user_data["po_box"], user_data["street_area"], user_data["country"], user_data["state"], user_data["city"], user_data["zipcode"], user_data["mobile_number"])

    def signup_user(self, user_data):
        self.enter_user_details(user_data)
        self.click_create_account()
        self.is_account_created()
        self.log.info(f"Account created with email {user_data['email']}")
        self.user_actions.click_continue_btn()
        self.user_asserts.is_user_logged_in(user_data["first_name"], user_data["last_name"])
        self.log.info(f"User logged in with email {user_data['email']}")

    def signup_user_and_delete_account(self, user_data):
        self.signup_user(user_data)
        self.user_actions.delete_account()
        self.log.info(f"User account with email {user_data['email']} is deleted")
        self.user_asserts.is_account_deleted()
        self.user_actions.click_continue_btn()

    def signup_user_and_logout(self, user_data):
        self.signup_user(user_data)
        self.user_actions.logout_account()
        self.log.info("User logged out")
        self.user_actions.naviagte_to_home()
