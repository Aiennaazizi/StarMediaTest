from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class SearchPage(BasePage):

    # locators
    SEARCH_INPUT = (By.ID, "buy_keywords")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button.button--search")

    def __init__(self, driver):
        super().__init__(driver)

    def search_to_buy(self, keyword):
        self.enter_text(self.SEARCH_INPUT, keyword)
        self.click(self.SEARCH_BUTTON)