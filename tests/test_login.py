import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from selenium.webdriver.common.by import By


# 1️⃣ Valid Login Test
def test_valid_login(driver):
    login = LoginPage(driver)
    dashboard = DashboardPage(driver)

    login.login("Admin", "admin123")
    assert dashboard.is_logged_in()


# 2️⃣ Invalid Username Test
def test_invalid_username(driver):
    login = LoginPage(driver)
    login.login("WrongUser", "admin123")

    error = driver.find_element(By.XPATH, "//p[contains(@class,'alert-content-text')]").text
    assert "Invalid credentials" in error


# 3️⃣ Invalid Password Test
def test_invalid_password(driver):
    login = LoginPage(driver)
    login.login("Admin", "wrongpass")

    error = driver.find_element(By.XPATH, "//p[contains(@class,'alert-content-text')]").text
    assert "Invalid credentials" in error


# 4️⃣ Empty Credentials Test
def test_empty_credentials(driver):
    login = LoginPage(driver)
    login.login("", "")

    required_fields = driver.find_elements(By.XPATH, "//span[text()='Required']")
    assert len(required_fields) > 0


# 5️⃣ Logout Test (End-to-End Flow)
def test_logout(driver):
    login = LoginPage(driver)
    dashboard = DashboardPage(driver)

    login.login("Admin", "admin123")
    assert dashboard.is_logged_in()

    # Click profile dropdown
    driver.find_element(By.CLASS_NAME, "oxd-userdropdown-name").click()

    # Click logout
    driver.find_element(By.XPATH, "//a[text()='Logout']").click()

    assert "login" in driver.current_url.lower()