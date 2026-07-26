from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class RegistrationPage(BasePage):

    EMAIL_FIELD = (By.ID, "email")
    PASSWORD_FIELD = (By.ID, "password")
    CONFIRM_PASSWORD_FIELD = (By.ID, "password_confirmation")
    NAME_FIELD = (By.ID, "name")
    MOBILE_FIELD = (By.ID, "mobile_no")

    NEWSLETTER_CHECKBOX = (By.ID, "newsletter")
    PROPERTY_AGENT_CHECKBOX = (By.ID, "category")

    DOB_INPUT = (By.ID, "date_of_birth")
    DATEPICKER_SWITCH = (By.CSS_SELECTOR, ".datepicker-switch")
    DATEPICKER_PREV = (By.CSS_SELECTOR, ".datepicker th.prev")
    DATEPICKER_YEAR = (By.XPATH, "//span[@class='year' and text()='{year}']")
    DATEPICKER_MONTH = (By.XPATH, "//span[@class='month' and text()='{month}']")
    DATEPICKER_DAY = (By.XPATH, "//td[contains(@class,'day') and not(contains(@class,'old')) and not(contains(@class,'new')) and text()='{day}']")

    ECODE_FIELD = (By.ID, "ecode")
    REN_CODE_FIELD = (By.ID, "ren_code")

    BUSINESS_CARD_UPLOAD = (By.ID, "business_card")

    TERMS_LINK = (By.LINK_TEXT, "Terms and Conditions")
    PRIVACY_POLICY_LINK = (By.LINK_TEXT, "Privacy Policy")

    REGISTER_BUTTON = (By.ID, "submit-btn")

    def __init__(self, driver):
        super().__init__(driver)

    #registration form

    def enter_email(self, email):
        self.enter_text(self.EMAIL_FIELD, email)

    def enter_password(self, password):
        self.enter_text(self.PASSWORD_FIELD, password)

    def enter_confirm_password(self, password):
        self.enter_text(self.CONFIRM_PASSWORD_FIELD, password)

    def enter_name(self, name):
        self.enter_text(self.NAME_FIELD, name)

    def enter_mobile(self, mobile):
        self.enter_text(self.MOBILE_FIELD, mobile)

    def set_date_of_birth(self, year, month_abbr, day):
        self.click(self.DOB_INPUT)
        self.click_visible(self.DATEPICKER_SWITCH)   # Days -> Months
        self.click_visible(self.DATEPICKER_SWITCH)   # Months -> Years

        decade_start = (year // 10) * 10
        current_text = self.get_text_visible(self.DATEPICKER_SWITCH)
        attempts = 0
        while str(decade_start) not in current_text and attempts < 20:
            self.click_visible(self.DATEPICKER_PREV)
            current_text = self.get_text_visible(self.DATEPICKER_SWITCH)
            attempts += 1

        year_locator = (By.XPATH, f"//span[@class='year' and text()='{year}']")
        self.click(year_locator)

        month_locator = (By.XPATH, f"//span[@class='month' and text()='{month_abbr}']")
        self.click(month_locator)

        day_locator = (By.XPATH, f"//td[contains(@class,'day') and not(contains(@class,'old')) and not(contains(@class,'new')) and text()='{day}']")
        self.click(day_locator)

    def enter_agency_code(self, code):
        self.enter_text(self.ECODE_FIELD, code)

    def enter_ren_code(self, ren_code):
        self.enter_text(self.REN_CODE_FIELD, ren_code)

    
    # Checkbox

    def uncheck_newsletter(self):

        checkbox = self.wait.until(
            EC.element_to_be_clickable(self.NEWSLETTER_CHECKBOX)
    )

        if checkbox.is_selected():
            checkbox.click()


    def select_property_agent(self):

        checkbox = self.wait.until(
            EC.element_to_be_clickable(self.PROPERTY_AGENT_CHECKBOX)
    )

        if not checkbox.is_selected():
            checkbox.click()

  
    # Upload


    def upload_business_card(self, file_path):
        self.upload_file(self.BUSINESS_CARD_UPLOAD, file_path)


    # Links

    def open_terms(self):
        existing_handles = self.get_all_windows()
        self.click(self.TERMS_LINK)
        self.switch_to_new_window(existing_handles)

    def open_privacy_policy(self):
        existing_handles = self.get_all_windows()
        self.click(self.PRIVACY_POLICY_LINK)
        self.switch_to_new_window(existing_handles)

            
    # Assertions / Validation

    def is_register_button_displayed(self):
        return self.is_displayed(self.REGISTER_BUTTON)

    def get_name_value(self):
        return self.driver.find_element(self.NAME_FIELD).get_attribute("value")

    def get_email_value(self):
        return self.driver.find_element(self.EMAIL_FIELD).get_attribute("value")

    def get_mobile_value(self):
        return self.driver.find_element(self.MOBILE_FIELD).get_attribute("value")