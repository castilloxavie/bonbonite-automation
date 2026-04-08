from data.test_data import VALID_USER
from pages.home_page import HomePage
from pages.login_page import LoginPage


def test_login_success(page, base_url):
    home_page = HomePage(page)
    login_page = LoginPage(page)

    home_page.open_url(base_url)
    home_page.open_my_account()
    login_page.login(VALID_USER["id_number"], VALID_USER["password"])

    assert "/mi-cuenta/" in page.url
