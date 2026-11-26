from selenium.webdriver.common.by import By
from .base_page import BasePage

class AddRemovePage(BasePage):
    ADD_BUTTON = (By.XPATH, "//button[text()='Add Element']")
    DELETE_BUTTON = (By.CLASS_NAME, "added-manually")

    def add_element(self):
        self.click(self.ADD_BUTTON)
        return self

    def delete_element(self):
        self.click(self.DELETE_BUTTON)
        return self

    def get_delete_buttons_count(self):
        return len(self.driver.find_elements(*self.DELETE_BUTTON))