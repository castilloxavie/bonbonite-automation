from data.test_data import UPDATED_PROFILE, VALID_USER
from pages.account_page import AccountPage
from pages.home_page import HomePage
from pages.login_page import LoginPage


def test_edit_profile_success(page, base_url):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    account_page = AccountPage(page)

    home_page.open_url(base_url)
    home_page.open_my_account()
    login_page.login(VALID_USER["id_number"], VALID_USER["password"])
    account_page.open_edit_account()
    account_page.update_profile(UPDATED_PROFILE)

    profile_values = account_page.get_profile_values()

    assert profile_values["first_name"] == UPDATED_PROFILE["first_name"]
    assert profile_values["last_name"] == UPDATED_PROFILE["last_name"]
    assert profile_values["birth_date"] == UPDATED_PROFILE["birth_date"]
    assert profile_values["aux_email"] == UPDATED_PROFILE["aux_email"]
