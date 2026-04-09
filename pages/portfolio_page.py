import allure
from selene import browser, have


class PortfolioPage:

    TITLE = '.title_page span'

    @allure.step("Check portfolio page opened")
    def should_be_opened(self):
        browser.element(self.TITLE).should(have.text('ПРОЕКТЫ'))