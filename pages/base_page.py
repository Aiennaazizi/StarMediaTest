import os
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator):
        return self.wait.until(
        EC.visibility_of_element_located(locator))

    def find_elements(self, locator):
        return self.wait.until(
        EC.presence_of_all_elements_located(locator)
    )

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator)
        )
        element.click()

    def click_visible(self, locator):
        elements = self.wait.until(EC.presence_of_all_elements_located(locator))
        for element in elements:
            if element.is_displayed():
                element.click()
                return
        raise Exception(f"No visible element found for locator: {locator}")

    def enter_text(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator)
        )
        element.clear()
        element.send_keys(text) 

    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator)
        )
        return element.text

    def is_displayed(self, locator):
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        return element.is_displayed()

    def upload_file(self, locator, file_path):
        file_path = os.path.abspath(file_path)
        
        element = self.wait.until(EC.presence_of_element_located(locator)
        )
        element.send_keys(file_path)

# Window Handling

    def get_current_window(self):
        return self.driver.current_window_handle

    def switch_to_new_window(self, existing_handles):
        self.wait.until(
            lambda driver: len(driver.window_handles) > len(existing_handles)
        )
        new_handles = set(self.driver.window_handles) - set(existing_handles)
        new_window = new_handles.pop()  # grabs the truly new window
        self.driver.switch_to.window(new_window)

    def switch_to_window(self, window):
        self.driver.switch_to.window(window)

    def get_all_windows(self):
        return self.driver.window_handles

    def close_current_window(self):
        self.driver.close()

    def get_window_count(self):
        return len(self.driver.window_handles)

    def get_page_title(self):
        return self.driver.title

    def get_current_url(self):
        return self.driver.current_url

    def get_text_visible(self, locator):
        elements = self.wait.until(EC.presence_of_all_elements_located(locator))
        for element in elements:
            if element.is_displayed():
                return element.text
        raise Exception(f"No visible element found for locator: {locator}")