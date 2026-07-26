from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class ComparePage(BasePage):

    ENQUIRY_NAME_FIELD = (By.ID, "enquiry_name")
    ENQUIRY_PHONE_FIELD = (By.ID, "enquiry_phone")
    ENQUIRY_EMAIL_FIELD = (By.ID, "enquiry_email")
    CLOSE_BUTTON = (By.CSS_SELECTOR, "button.close[data-dismiss='modal']")

    def __init__(self, driver):
        super().__init__(driver)

    def click_send_enquiry(self, property_id):
        locator = (By.CSS_SELECTOR, f"div[id*='{property_id}']")
        button = self.wait.until(EC.element_to_be_clickable(locator))   # FIXED — now waits
        button.click()

    def is_enquiry_form_displayed(self):
        return (
            self.is_displayed(self.ENQUIRY_NAME_FIELD)
            and self.is_displayed(self.ENQUIRY_PHONE_FIELD)
            and self.is_displayed(self.ENQUIRY_EMAIL_FIELD)
        )

    def fill_enquiry_form(self, name, phone, email):
        self.enter_text(self.ENQUIRY_NAME_FIELD, name)
        self.enter_text(self.ENQUIRY_PHONE_FIELD, phone)
        self.enter_text(self.ENQUIRY_EMAIL_FIELD, email)

    def close_enquiry_form(self):
        self.click(self.CLOSE_BUTTON)