from locator.product_locators import ProductLocators
from pages.base_page import BasePage


class ProductPage(BasePage):
    def open_product(self):
        self.click(ProductLocators.PRODUCT_IMAGE)

    def select_size(self, size):
        selector = ProductLocators.SIZE_BUTTON_TEMPLATE.format(size=size)
        self.click(selector)

    def add_to_cart(self):
        self.click(ProductLocators.ADD_TO_CART_BUTTON)

    def get_product_title(self):
        return self.get_text(ProductLocators.PRODUCT_TITLE)
