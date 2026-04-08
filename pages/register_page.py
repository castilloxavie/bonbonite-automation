from locator.register_locators import RegisterLocators
from pages.base_page import BasePage


class RegisterPage(BasePage):
    def open_register_form(self):
        self.click(RegisterLocators.OPEN_REGISTER)

    def register_user(self, user_data):
        self.fill(RegisterLocators.DOCUMENT, user_data["document"])
        self.fill(RegisterLocators.FIRST_NAME, user_data["first_name"])
        self.fill(RegisterLocators.LAST_NAME, user_data["last_name"])
        self.fill(RegisterLocators.EMAIL, user_data["email"])
        self.fill(RegisterLocators.PASSWORD, user_data["password"])
        self.fill(RegisterLocators.CONFIRM_PASSWORD, user_data["confirm_password"])
        self.click(RegisterLocators.ACCEPT_TERMS)
        self.click(RegisterLocators.SUBMIT_BUTTON)
