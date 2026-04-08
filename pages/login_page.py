from locator.login_locators import LoginLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    def open_login_form(self):
        self.click(LoginLocators.MY_ACCOUNT)

    def login(self, id_number, password):
        self.fill(LoginLocators.ID_NUMBER, id_number)
        self.fill(LoginLocators.PASSWORD, password)
        self.click(LoginLocators.LOGIN_BUTTON)
