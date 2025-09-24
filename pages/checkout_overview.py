from selenium.webdriver.common.by import By
from pages.checkout_complete import CheckoutCompletePage
from pages.base_page import BasePage

class CheckoutOverviewPage(BasePage):
    finish_button = (By.NAME,'finish')

    def __init__(self,driver):
        super().__init__(driver)

    def click_finish_button(self):
        self.click(self.finish_button) 
        return CheckoutCompletePage(self.driver)