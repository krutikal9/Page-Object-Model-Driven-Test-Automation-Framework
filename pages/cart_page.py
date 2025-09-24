from selenium.webdriver.common.by import By
from pages.checkout_info_page import CheckoutInfoPage
from pages.base_page import BasePage


class CartPage(BasePage):
    checkout_button = (By.ID,'checkout')

    def __init__(self,driver):
        super().__init__(driver)

    def click_checkout_button(self):
        self.click(self.checkout_button)
        return CheckoutInfoPage(self.driver)

