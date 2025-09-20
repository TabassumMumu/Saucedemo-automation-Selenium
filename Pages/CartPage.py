from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.cart_items = (By.CLASS_NAME, "cart_item")
        self.remove_buttons = (By.CSS_SELECTOR, "button.cart_button")
        self.checkout_button = (By.ID, "checkout")

    def remove_product(self, index):
        buttons = self.driver.find_elements(*self.remove_buttons)
        if index < len(buttons):
            buttons[index].click()

    def proceed_to_checkout(self):
        wait = WebDriverWait(self.driver, 20)

        checkout = wait.until(EC.presence_of_element_located(self.checkout_button))
        self.driver.execute_script("arguments[0].scrollIntoView();", checkout)
        checkout = wait.until(EC.element_to_be_clickable(self.checkout_button))
        checkout.click()
