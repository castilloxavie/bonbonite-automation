from locator.home_locators import HomeLocators
from pages.base_page import BasePage


class HomePage(BasePage):
    def open_my_account(self):
        self.click(HomeLocators.MY_ACCOUNT)

    def open_register(self):
        self.click(HomeLocators.REGISTER_LINK)

    def open_shoes_module(self):
        self.click(HomeLocators.SHOES_MODULE)

    def search_product(self, text):
        self.fill(HomeLocators.SEARCH_INPUT, text)

    def open_first_product(self):
        self.click(HomeLocators.FIRST_PRODUCT)

    def open_cart(self):
        self.click(HomeLocators.CART_LINK)

    def open_pqrs(self):
        self.click(HomeLocators.MENU_BUTTON)
        self.click(HomeLocators.PQRS_LINK)
