from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver,10)

    def find(self,locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element
    
    def find_multiple(self,locator):
        multiple_element = self.wait.until(EC.visibility_of_all_elements_located(locator))
        return multiple_element

    def enter_input(self,locator,value):
        self.find(locator).send_keys(value)

    def click(self,locator):
        self.find(locator).click()

    def get_text(self,locator):
       return self.find(locator).text