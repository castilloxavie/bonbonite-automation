from locator.pqrs_locators import PqrsLocators
from pages.base_page import BasePage


class PqrsPage(BasePage):
    def submit_request(self, pqrs_data):
        self.click(PqrsLocators.STORE_SELECT)
        self.page.get_by_role("option", name=pqrs_data["store"]).click()
        self.fill(PqrsLocators.FULL_NAME, pqrs_data["customer_name"])
        self.fill(PqrsLocators.ADDRESS, pqrs_data["address"])
        self.click(PqrsLocators.DOCUMENT_TYPE_SELECTED)
        self.page.get_by_role("option", name=pqrs_data["document_type"]).click()
        self.fill(PqrsLocators.DOCUMENT_NUMBER, pqrs_data["document_number"])
        self.fill(PqrsLocators.PHONE, pqrs_data["phone"])
        self.fill(PqrsLocators.EMAIL, pqrs_data["email"])
        self.page.get_by_role("combobox", name="Selecciona una opción").click()
        self.page.get_by_role("option", name=pqrs_data["request_type"]).click()
        self.fill(PqrsLocators.DESCRIPTION, pqrs_data["description"])
        self.click(PqrsLocators.TERMS_CHECKBOX)
        self.click(PqrsLocators.SUBMIT_BUTTON)

    def is_submit_button_visible(self):
        return self.is_visible(PqrsLocators.SUBMIT_BUTTON)
