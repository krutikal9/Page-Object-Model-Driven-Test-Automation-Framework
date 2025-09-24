from selenium.webdriver.common.by import By
from pages.checkout_overview import CheckoutOverviewPage
from pages.base_page import BasePage


class CheckoutInfoPage(BasePage):
    first_name_input = (By.NAME,'firstName')
    last_name_input = (By.NAME,'lastName')
    zip_code_input = (By.NAME,'postalCode')
    continue_button = (By.NAME,'continue')

    def __init__(self,driver):
        super().__init__(driver)

    def enter_firstname(self,firstname):
        self.enter_input(self.first_name_input,firstname)

    def enter_lastname(self,lastname):
        self.enter_input(self.last_name_input,lastname)

    def enter_zip_code(self, zipcode):
        self.enter_input(self.zip_code_input,zipcode)

    def click_continue_button(self):
        self.click(self.continue_button)

    def checkout(self,firstname,lastname,zipcode):
        self.enter_firstname(firstname)
        self.enter_lastname(lastname)
        self.enter_zip_code(zipcode)
        self.click_continue_button()
        return CheckoutOverviewPage(self.driver)