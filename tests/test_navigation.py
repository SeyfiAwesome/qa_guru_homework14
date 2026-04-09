from pages.main_page import MainPage
from pages.portfolio_page import PortfolioPage


def test_portfolio_navigation():
    main = MainPage()
    portfolio = PortfolioPage()

    main.open()
    main.go_to_portfolio()
    portfolio.should_be_opened()