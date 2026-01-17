from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")

    def add_item_to_cart(self, item_name):
        button = self.driver.find_element(
            By.XPATH,
            f"//div[text()='{item_name}']/ancestor::div[@class='inventory_item']//button"
        )
        button.click()

    def get_items_count(self):
        return len(self.driver.find_elements(*self.INVENTORY_ITEMS))

    def open_cart(self):
        self.driver.find_element(*self.CART_ICON).click()
