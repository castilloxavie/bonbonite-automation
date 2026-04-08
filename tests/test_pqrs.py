from data.test_data import PQRS_DATA
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.pqrs_page import PqrsPage
from data.test_data import VALID_USER


def test_submit_pqrs(page, base_url):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    pqrs_page = PqrsPage(page)

    home_page.open_url(base_url)
    home_page.open_my_account()
    login_page.login(VALID_USER["id_number"], VALID_USER["password"])
    home_page.open_pqrs()
    pqrs_page.submit_request(PQRS_DATA)

    assert "/pqrs/" in page.url
