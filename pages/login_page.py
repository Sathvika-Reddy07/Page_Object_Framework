from selenium.webdriver.common.by import By
from utils.helpers import click, type_text
from utils.decorators import capture_screenshot_on_fail

class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.username = (By.NAME, "username")
        self.password = (By.NAME, "password")
        self.login_btn = (By.XPATH, "//button[@type='submit']")

    @capture_screenshot_on_fail
    def login(self, user, pwd):
        type_text(self.driver, self.username, user)
        type_text(self.driver, self.password, pwd)
        click(self.driver, self.login_btn)