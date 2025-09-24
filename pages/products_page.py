from selenium.webdriver.common.by import By
from pages.cart_page import CartPage
from pages.base_page import BasePage


class ProductsPage(BasePage):
    add_to_cart_button = (By.XPATH,"//button[text()='Add to cart']")
    cart_count_span = (By.XPATH,"//span[@data-test='shopping-cart-badge']")
    cart_button = (By.XPATH,"//a[@class='shopping_cart_link']")


    def __init__(self,driver):
        super().__init__(driver)

    def add_items_to_cart(self):
        add_to_cart_buttons_list = self.find_multiple(self.add_to_cart_button)
        for button in add_to_cart_buttons_list:
            button.click()

    def validate_cart_count(self):
        count = self.get_text(self.cart_count_span)
#        print(count,type(count))
        assert int(count) == 6

    def click_cart_button(self):
        self.click(self.cart_button)
        return CartPage(self.driver)

    
