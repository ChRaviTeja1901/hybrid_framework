from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class WebdriverUtils:
    def __init__(self, driver):
        self.driver = driver

    def scroll_to_view(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView", element)

    def scroll_by_offset(self, element):
        y = element.location['y'] - 5
        self.driver.execute_script(f"window.scrollTo(0, {y})")

    def wait_for_element_visible(self, element, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(element))

    def wait_for_element_presence(self, element, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(element))

    def wait_for_element_clickable(self, element, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(element))