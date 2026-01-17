from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # 10 seconds wait

    # Click an element when clickable
    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    # Type text into an input element
    def type(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    # Wait until element is visible
    def until_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    # Wait until element is clickable
    def until_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))
