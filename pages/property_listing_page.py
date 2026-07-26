from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class PropertyListingPage(BasePage):

    # locators
    PROPERTY_CARD = (By.CSS_SELECTOR, "div.property__body.property__meta")
    PROPERTY_PRICE = (By.CSS_SELECTOR, "h4.property__price")
    PROPERTY_LOCATION = (By.CSS_SELECTOR, "p.property__location")
    PROPERTY_URL_LINK = (By.CSS_SELECTOR, "a[itemprop='url']")

    def __init__(self, driver):
        super().__init__(driver)

    def get_property_price(self, index):
        cards = self.find_elements(self.PROPERTY_CARD)
        card = cards[index]
        return card.find_element(*self.PROPERTY_PRICE).text

    def get_property_location(self, index):
        cards = self.find_elements(self.PROPERTY_CARD)
        card = cards[index]
        return card.find_element(*self.PROPERTY_LOCATION).text

    def get_property_id(self, index):
        cards = self.find_elements(self.PROPERTY_CARD)
        card = cards[index]
        url = card.find_element(*self.PROPERTY_URL_LINK).get_attribute("href")
        return url.rstrip("/").split("/")[-1]

    def click_bookmark_by_index(self, index):
        property_id = self.get_property_id(index)
        icon = self.driver.find_element(By.CSS_SELECTOR, f"i[id*='{property_id}']")
        icon.click()
        self.wait.until(
            lambda driver: "fas" in icon.get_attribute("class")
        )