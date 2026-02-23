from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DashboardPage:

    def __init__(self, driver):
        self.driver = driver
        self.user_dropdown = (By.CLASS_NAME, "oxd-userdropdown-name")

    def is_logged_in(self):
        wait = WebDriverWait(self.driver, 20)
        wait.until(EC.url_contains("dashboard"))
        element = wait.until(
            EC.visibility_of_element_located(self.user_dropdown)
        )
        return element.is_displayed()