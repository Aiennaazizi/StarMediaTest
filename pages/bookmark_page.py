from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class BookmarkPage(BasePage):

    BOOKMARK_NAV_ICON = (By.CSS_SELECTOR, "div.bookmark.dropdown .bookmark__button")
    BOOKMARK_ITEMS = (By.CSS_SELECTOR, "#bookmark_list_classifieds .bookmark__list")
    BOOKMARK_CHECKBOX_LABELS = (By.CSS_SELECTOR, "#bookmark_list_classifieds label.fill-checkbox")
    COMPARE_BUTTON = (By.ID, "compare_classifieds")

    def __init__(self, driver):
        super().__init__(driver)

    def open_bookmarked_section(self):
        self.click(self.BOOKMARK_NAV_ICON)

    def get_bookmarked_count(self):
        items = self.find_elements(self.BOOKMARK_ITEMS)
        return len(items)

    def wait_for_bookmarked_count(self, expected_count):
        self.wait.until(
            lambda driver: len(driver.find_elements(*self.BOOKMARK_ITEMS)) == expected_count
        )

    def select_bookmark(self, index):
        labels = self.find_elements(self.BOOKMARK_CHECKBOX_LABELS)
        labels[index].click()

    def click_compare(self):
        self.click(self.COMPARE_BUTTON)
        self.wait.until(lambda driver: "compare_bookmark" in driver.current_url.lower())