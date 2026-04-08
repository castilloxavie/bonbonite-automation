from locator.cart_locators import CartLocators
from pages.base_page import BasePage


class CartPage(BasePage):
    def open_cart(self):
        self.open_url("https://www.bon-bonite.com/carrito/")

    def is_product_visible_in_cart(self):
        return self.is_visible(CartLocators.CART_ITEM)
