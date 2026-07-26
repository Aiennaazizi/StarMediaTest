from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):

    #locators
    LOGIN_BUTTON = (By.ID, "log-txt")
    CREATE_ACCOUNT_BUTTON = (By.LINK_TEXT, "Create an account")
    LOGIN_EMAIL_FIELD = (By.NAME, "email")
    LOGIN_PASSWORD_FIELD = (By.NAME, "password")
    LOGIN_SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit' and normalize-space()='Login']")
    LOGOUT_BUTTON = (By.CSS_SELECTOR, "a[href='https://connect.starproperty.my/auth/logout']")

    def __init__(self, driver):
        super().__init__(driver)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def click_create_account(self):
        self.click(self.CREATE_ACCOUNT_BUTTON)

    def is_login_page_displayed(self):
            return self.is_displayed(self.LOGIN_EMAIL_FIELD)

    def login(self, email, password):
        self.enter_text(self.LOGIN_EMAIL_FIELD, email)
        self.enter_text(self.LOGIN_PASSWORD_FIELD, password)
        self.click(self.LOGIN_SUBMIT_BUTTON)

    def go_to_dashboard(self):
        self.click(self.LOGIN_BUTTON)
        self.wait.until(lambda driver: "connect.starproperty.my" in driver.current_url)

    def logout(self):
        self.click_visible(self.LOGOUT_BUTTON)
        self.wait.until(lambda driver: driver.current_url == "https://www.starproperty.my/")