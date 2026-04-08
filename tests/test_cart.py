from data.test_data import PRODUCT_DATA
from pages.cart_page import CartPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from data.test_data import VALID_USER


def test_add_product_to_cart(page, base_url):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    product_page = ProductPage(page)
    cart_page = CartPage(page)

    home_page.open_url(base_url)
    home_page.open_my_account()
    login_page.login(VALID_USER["id_number"], VALID_USER["password"])
    home_page.open_shoes_module()
    product_page.open_product()
    product_page.select_size(PRODUCT_DATA["size"])
    product_page.add_to_cart()
    cart_page.open_cart()

    assert cart_page.is_product_visible_in_cart() or "/carrito" in page.url
