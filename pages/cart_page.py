from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    CHECKOUT_BTN = (By.ID, "checkout")

    def click_checkout(self):
        self.until_visible(self.CHECKOUT_BTN).click()
