from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver import ActionChains
from datetime import date
from utils.base_page import BasePage


class WebFormPage(BasePage):

    # ===== Locators =====
    TEXT_INPUT = (By.ID, "my-text-id")
    PASSWORD = (By.NAME, "my-password")
    TEXTAREA = (By.XPATH, "//textarea")
    DROPDOWN = (By.NAME, "my-select")
    DATALIST = (By.XPATH, "//input[@placeholder='Type to search...']")
    FILE_INPUT = (By.NAME, "my-file")
    CHECKBOX = (By.ID, "my-check-1")
    DATE = (By.NAME, "my-date")
    READONLY = (By.NAME, "my-readonly")
    COLOR = (By.NAME, "my-colors")
    RANGE = (By.NAME, "my-range")
    SUBMIT = (By.XPATH, "//button")

    # ===== Actions =====

    def open_page(self):
        self.driver.get("https://www.selenium.dev/selenium/web/web-form.html")

    def enter_text(self, name):
        self.send_keys(self.TEXT_INPUT, name)

    def enter_password(self, password):
        self.send_keys(self.PASSWORD, password)

    def enter_textarea(self, text):
        self.send_keys(self.TEXTAREA, text)

    def select_dropdown(self, value):
        dropdown = Select(self.driver.find_element(*self.DROPDOWN))
        dropdown.select_by_visible_text(value)

    def enter_datalist(self, value):
        self.send_keys(self.DATALIST, value)

    def upload_file(self, path):
        self.driver.find_element(*self.FILE_INPUT).send_keys(path)

    def click_checkbox(self):
        self.click(self.CHECKBOX)

    def select_today_date(self):
        today = str(date.today())
        self.driver.find_element(*self.DATE).send_keys(today)

    def move_to_readonly(self):
        actions = ActionChains(self.driver)
        element = self.driver.find_element(*self.READONLY)
        actions.move_to_element(element).click().perform()

    def pick_color(self, color):
        self.driver.find_element(*self.COLOR).send_keys(color)

    def move_slider(self):
        slider = self.driver.find_element(*self.RANGE)
        initial = slider.get_attribute("value")

        ActionChains(self.driver) \
            .click_and_hold(slider) \
            .move_by_offset(150, 0) \
            .release() \
            .perform()

        return initial

    def click_submit(self):
        self.click(self.SUBMIT)
