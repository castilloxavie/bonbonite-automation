from data.test_data import REGISTER_USER
from pages.home_page import HomePage
from pages.register_page import RegisterPage


def test_register_success(page, base_url):
    home_page = HomePage(page)
    register_page = RegisterPage(page)

    home_page.open_url(base_url)
    home_page.open_my_account()
    register_page.open_register_form()
    register_page.register_user(REGISTER_USER)

    assert "/mi-cuenta/" in page.url
