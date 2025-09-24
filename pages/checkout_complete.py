from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutCompletePage(BasePage):
    thankyou_message = (By.XPATH,"//h2[@class='complete-header']")

    def __init__(self,driver):
        super().__init__(driver)
    
    def test_thankyou_message(self):
        message =self.find(self.thankyou_message)
        print('Completed')


