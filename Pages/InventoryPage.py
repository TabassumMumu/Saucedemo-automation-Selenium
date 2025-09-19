from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.sort_dropdown = (By.CLASS_NAME, "product_sort_container")
        self.add_to_cart_buttons = (By.CSS_SELECTOR, "button.btn_inventory")
        self.cart_icon = (By.CLASS_NAME, "shopping_cart_link")

    def sort_by(self, option_text):
        select = Select(self.driver.find_element(*self.sort_dropdown))
        select.select_by_visible_text(option_text)

    def add_products(self, count=3):
        buttons = self.driver.find_elements(*self.add_to_cart_buttons)
        for i in range(count):
            buttons[i].click()

    def go_to_cart(self):
        self.driver.find_element(*self.cart_icon).click()
