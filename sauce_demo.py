from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pytest

@pytest.fixture(scope='module')
def driver():
    print('Fixture called')
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")

    d = webdriver.Chrome(options=options)
    d.maximize_window()

    d.implicitly_wait(10)
    yield d

def test_login(driver):
    driver.get('https://www.saucedemo.com/')
    username_input = driver.find_element(By.ID,'user-name').send_keys("standard_user")
    password_input = driver.find_element(By.ID,'password').send_keys("secret_sauce")
    login_button = driver.find_element(By.ID,'login-button').click()


def test_add_to_cart(driver):
    add_items_to_cart = driver.find_elements(By.XPATH,"//button[text()='Add to cart']")
    for item in add_items_to_cart:
        item.click()

def test_validate_cart(driver):
    items_in_cart = driver.find_element(By.XPATH,"//span[@data-test='shopping-cart-badge']")
#    print(items_in_cart.text)
    assert int(items_in_cart.text) == 6

def test_checkout(driver):
    cart_button = driver.find_element(By.XPATH,"//a[@class='shopping_cart_link']").click()
    checkout_button = driver.find_element(By.ID,'checkout').click()
#    print('Done')

def test_checkout_info(driver):
    first_name_input = driver.find_element(By.NAME,'firstName').send_keys('Krutika')
    Last_name_input = driver.find_element(By.NAME,'lastName').send_keys('Latkar')
    zip_code_input = driver.find_element(By.NAME,'postalCode').send_keys('M2j 3k4')
    continue_button = driver.find_element(By.NAME,'continue').click()
    print('calling checkout info')

def test_checkout_overview(driver):
    finish_button = driver.find_element(By.NAME,'finish').click()

def test_thankyou_message(driver):
    message = driver.find_element(By.XPATH,"//h2[@class='complete-header']")
    assert message.text == 'Thank you for your order!', 'Testing Failed'
    print('thank you call')



