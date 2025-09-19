import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

from Pages.LoginPage import LoginPage
from Pages.InventoryPage import InventoryPage
from Pages.CartPage import CartPage
from Pages.CheckOutPage import CheckoutPage
from Pages.MenuPage import MenuPage

@pytest.fixture()
def driver():
    options = Options()
    options.add_argument("--incognito")
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(
        service=ChromeService(ChromeDriverManager().install()),
        options=options
    )
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

def test_checkout_flow(driver):
    # Step 1: Login
    login = LoginPage(driver)
    login.open_page("https://www.saucedemo.com/")
    time.sleep(1)
    login.enter_username("standard_user")
    time.sleep(1)
    login.enter_password("secret_sauce")
    time.sleep(1)
    login.click_login()

    # Step 2: Sorting by Name and Price
    inventory = InventoryPage(driver)
    inventory.sort_by("Name (A to Z)")
    time.sleep(1)
    inventory.sort_by("Price (low to high)")
    time.sleep(1)

    # Step 3: Add 3 Products in the Cart
    inventory.add_products(3)
    time.sleep(1)

    # Step 4: Remove the 2nd Product from the Cart
    inventory.go_to_cart()
    cart = CartPage(driver)
    time.sleep(1)
    cart.remove_product(1)
    time.sleep(1)
    cart.proceed_to_checkout()
    time.sleep(1)

    # Step 5: Complete the Checkout Process
    checkout = CheckoutPage(driver)
    checkout.fill_details("Tabassum", "Mumu", "1212")
    time.sleep(1)
    checkout.continue_checkout()
    time.sleep(1)
    checkout.finish_checkout()
    time.sleep(1)

    assert "Thank you for your order!" in checkout.get_success_message()

    # Step 6: Logout
    menu = MenuPage(driver)
    time.sleep(1)
    menu.logout()
    time.sleep(1)