import allure
from pages.main_page import MainPage
from data.users import valid_user, invalid_name_user, invalid_phone_user


@allure.feature("Заявка")
def test_success_request():
    page = MainPage()

    page.open()
    page.open_request_modal()
    page.fill_form(valid_user)
    page.accept_policy()
    page.submit()
    page.should_see_success()


@allure.feature("Заявка")
def test_invalid_phone():
    page = MainPage()

    page.open()
    page.open_request_modal()
    page.fill_form(invalid_phone_user)
    page.accept_policy()
    page.submit()
    page.should_see_phone_error()


@allure.feature("Заявка")
def test_empty_name():
    page = MainPage()

    page.open()
    page.open_request_modal()
    page.fill_form(invalid_name_user)
    page.accept_policy()
    page.submit()
    page.should_see_name_error()