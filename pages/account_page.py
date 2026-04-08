from locator.account_locators import AccountLocators
from pages.base_page import BasePage


class AccountPage(BasePage):
    def open_edit_account(self):
        self.hover(AccountLocators.USER_MENU)
        self.click(AccountLocators.EDIT_ACCOUNT_LINK)

    def update_profile(self, profile_data):
        self.click(AccountLocators.UPDATE_INFO_BUTTON)
        self.fill(AccountLocators.FIRST_NAME, profile_data["first_name"])
        self.fill(AccountLocators.LAST_NAME, profile_data["last_name"])
        self.fill(AccountLocators.BIRTH_DATE, profile_data["birth_date"])
        self.fill(AccountLocators.AUX_EMAIL, profile_data["aux_email"])
        self.select_option(AccountLocators.GENDER, profile_data["gender"])
        self.click(AccountLocators.SAVE_BUTTON)

    def get_profile_values(self):
        return {
            "first_name": self.get_value(AccountLocators.FIRST_NAME),
            "last_name": self.get_value(AccountLocators.LAST_NAME),
            "birth_date": self.get_value(AccountLocators.BIRTH_DATE),
            "aux_email": self.get_value(AccountLocators.AUX_EMAIL),
        }
