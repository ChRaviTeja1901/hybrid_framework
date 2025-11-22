import time

from selenium.webdriver.common.by import By

from utils.logger import custom_logger
from utils.user_utils import UserActions
from utils.user_utils import UserAssertions
from utils.webdriver_utils import WebdriverUtils
from selenium.webdriver.common.action_chains import ActionChains


class CartPage:
    log = custom_logger()
    cart = (By.XPATH, "//a[contains(text(), 'Cart')]")
    checkout = (By.XPATH, "//a[contains(@class, 'check_out')]")

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.user_actions = UserActions(self.driver)
        self.user_asserts = UserAssertions(self.driver, self.base_url)
        self.webdriver_utils = WebdriverUtils(self.driver)

    def navigate_to_cart(self):
        self.driver.find_element(*self.cart).click()
        self.user_asserts.is_cart_page()

    def cart_product_xpath(self, product_id):
        return By.XPATH, f"//tr[@id='product-{product_id}']"

    def cart_product_price_xpath(self, product_id):
        return By.XPATH, f"//tr[@id='product-{product_id}']//td[contains(@class, 'price')]//p"

    def cart_product_quantity_xpath(self, product_id):
        return By.XPATH, f"//tr[@id='product-{product_id}']//button"

    def cart_product_desc_xpath(self, product_id):
        return By.XPATH, f"//tr[@id='product-{product_id}']//td[contains(@class, 'desc')]//a"

    def cart_product_total_price_xpath(self, product_id):
        return By.XPATH, f"//tr[@id='product-{product_id}']//p[contains(@class, 'total')]"

    def verify_products_in_cart(self, products):
        for product_id, product_info in products.items():
            if product_info:
                self.webdriver_utils.scroll_by_offset(self.driver.find_element(*self.cart_product_xpath(product_id)))
                time.sleep(1)
                assert product_info["price"] == self.driver.find_element(*self.cart_product_price_xpath(product_id)).text
                assert product_info["description"] == self.driver.find_element(*self.cart_product_desc_xpath(product_id)).text
                assert product_info["quantity"] == self.driver.find_element(*self.cart_product_quantity_xpath(product_id)).text
                product_price = int(product_info["price"].split()[-1])
                assert f"Rs. {product_price * int(product_info['quantity'])}" == self.driver.find_element(*self.cart_product_total_price_xpath(product_id)).text

        self.log.info("Successfully verified cart items")

    def proceed_to_checkout(self):
        self.webdriver_utils.scroll_by_offset(self.driver.find_element(*self.checkout))
        self.driver.find_element(*self.checkout).click()
        self.log.info("Proceeding to checkout")