from pages.login_page import LoginPage
import pytest

@pytest.mark.parametrize('username,password',[('standard_user','secret_sauce')])
def test_end_to_end(driver,username,password):
    driver.get('https://www.saucedemo.com/')
    login_page = LoginPage(driver)
    products_page = login_page.login(username,password)

    products_page.add_items_to_cart()
    products_page.validate_cart_count()
    cart_page= products_page.click_cart_button()

    checkout_info_page= cart_page.click_checkout_button()

    checkout_overview_page = checkout_info_page.checkout('Krutika','Latkar','M2j 3K4')

    checkout_complete_page = checkout_overview_page.click_finish_button()

    checkout_complete_page.test_thankyou_message()

    
