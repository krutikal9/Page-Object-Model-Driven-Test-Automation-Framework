from selenium.webdriver.common.by import By
from pages.products_page import ProductsPage
from pages.base_page import BasePage

class LoginPage(BasePage):

    username_input = (By.ID,'user-name')
    password_input = (By.ID,'password')
    login_button = (By.ID,'login-button')

    def __init__(self,driver):
        super().__init__(driver)


    def enter_username(self,username):
        self.enter_input(self.username_input,username)

    def enter_password(self,password):
        self.enter_input(self.password_input,password)

    def click_login_button(self):
        self.click(self.login_button)

    def login(self,username,password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
        return ProductsPage(self.driver)
