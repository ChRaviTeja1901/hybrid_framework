from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

from utils.logger import custom_logger
from utils.user_utils import UserActions, UserAssertions
from utils.webdriver_utils import WebdriverUtils


class ProductPage:
    log = custom_logger()
    products = (By.XPATH, "//a[contains(text(), 'Products')]")
    success_btn = (By.XPATH, "//button[contains(text(), 'Continue')]")
    view_cart = (By.XPATH, "//u[contains(text(), 'Cart')]")
    custom_quantity = (By.XPATH, "//input[@id='quantity']")
    add_to_cart_btn = (By.XPATH, "//button[contains(@class, 'cart')]")

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.user_actions = UserActions(self.driver)
        self.user_asserts = UserAssertions(self.driver, self.base_url)
        self.webdriver_utils = WebdriverUtils(self.driver)

    def navigate_to_products(self):
        self.driver.find_element(*self.products).click()

    def add_to_cart_xpath(self, product_id):
        return By.XPATH, f"(//a[@data-product-id='{product_id}'])[2]"

    def product_xpath(self, product_id):
        return By.XPATH, f"//a[@data-product-id='{product_id}']//parent::div"

    def product_price_xpath(self, product_id):
        return By.XPATH, f"//a[@data-product-id='{product_id}']//parent::div//h2"

    def product_desc_xpath(self, product_id):
        return By.XPATH, f"//a[@data-product-id='{product_id}']//parent::div//p"

    def view_product_xpath(self, product_id):
        return By.XPATH, f"//a[@href='/product_details/{product_id}']"

    def click_continue_btn(self):
        self.webdriver_utils.wait_for_element_clickable(self.success_btn).click()

    def navigate_to_view_cart(self):
        self.webdriver_utils.wait_for_element_clickable(self.view_cart).click()
        self.user_asserts.is_cart_page()

    def get_product_info(self, product_id, quantity="1"):
        product_info = {"quantity": quantity, "price": self.driver.find_element(*self.product_price_xpath(product_id)).text,
                        "description": self.driver.find_element(*self.product_desc_xpath(product_id)).text}
        return product_info

    def add_product_to_cart(self, product_id):
        try:
            product = self.product_xpath(product_id)
            product_info = self.get_product_info(product_id)
            add_to_cart = self.add_to_cart_xpath(product_id)
            add_to_cart_ele = self.driver.find_element(*add_to_cart)
            product_ele = self.driver.find_element(*product)
            self.webdriver_utils.scroll_by_offset(product_ele)
            ActionChains(self.driver).move_to_element(product_ele).pause(1).move_to_element(add_to_cart_ele).pause(1).click().perform()
            self.log.info(f"Product with product id {product_id} added successfully to cart")
            return product_info
        except NoSuchElementException as e:
            self.log.error(f"No product found with id {product_id}")
            return None


    def add_product_to_cart_with_custom_quantity(self, product_id, quantity):
        self.user_actions.naviagte_to_home()
        self.user_asserts.is_home_page()
        try:
            product = self.product_xpath(product_id)
            product_info = self.get_product_info(product_id, quantity)
            product_ele = self.driver.find_element(*product)
            self.webdriver_utils.scroll_by_offset(product_ele)
            self.driver.find_element(*self.view_product_xpath(product_id)).click()
            custom_quantity_ele = self.driver.find_element(*self.custom_quantity)
            custom_quantity_ele.clear()
            custom_quantity_ele.send_keys(quantity)
            self.driver.find_element(*self.add_to_cart_btn).click()
            self.log.info(f"Product with id {product_id} with quantity {quantity} added successfully to cart")
            return product_info
        except NoSuchElementException as e:
            self.log.error(f"No product found with id {product_id}")
            return None

    def add_product_to_cart_and_continue(self, product_id):
        product_info = self.add_product_to_cart(product_id)
        if product_info:
            self.click_continue_btn()
        return product_info
