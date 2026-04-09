import allure
from selene import browser, have, be


class MainPage:

    REQUEST_BUTTON = '//a[text()="Оставить заявку"]'
    NAME_INPUT = 'input[placeholder="Имя"]'
    PHONE_INPUT = 'input[placeholder="Телефон"]'
    EMAIL_INPUT = 'input[placeholder="E-mail"]'
    CHECKBOX = 'label.agree-checkbox input[type="checkbox"]'
    SUBMIT_BUTTON = 'div.submit input[type="button"]'
    SUCCESS_MESSAGE = '//h2[contains(text(), "Спасибо")]'
    PRESENTATION_BUTTON = 'a[href="/upload/Prezent_MWI.ME.pdf"]'
    PORTFOLIO_LINK = 'a[href="/portfolio/"]'

    @allure.step("Open main page")
    def open(self):
        browser.open('https://mwi.me/')

    @allure.step("Open request modal")
    def open_request_modal(self):
        browser.element(self.REQUEST_BUTTON).click()
        browser.element('#modal_call').should(be.visible)

    @allure.step("Fill form")
    def fill_form(self, user):
        browser.element(self.NAME_INPUT).type(user.name)
        browser.element(self.PHONE_INPUT).type(user.phone)
        browser.element(self.EMAIL_INPUT).type(user.email)

    @allure.step("Accept privacy policy")
    def accept_policy(self):
        browser.element(self.CHECKBOX).click()

    @allure.step("Submit form")
    def submit(self):
        browser.element(self.SUBMIT_BUTTON).click()

    @allure.step("Check success message")
    def should_see_success(self):
        browser.element(self.SUCCESS_MESSAGE).should(be.visible)

    @allure.step("Check name validation error")
    def should_see_name_error(self):
        browser.element(self.NAME_INPUT).should(have.css_class('feedback-field-req'))

    @allure.step("Check phone validation error")
    def should_see_phone_error(self):
        browser.element(self.PHONE_INPUT).should(have.css_class('feedback-field-req'))

    @allure.step("Check presentation button clickable")
    def should_see_presentation_button(self):
        browser.element(self.PRESENTATION_BUTTON).should(be.clickable)

    @allure.step("Go to portfolio page")
    def go_to_portfolio(self):
        browser.element(self.PORTFOLIO_LINK).click()