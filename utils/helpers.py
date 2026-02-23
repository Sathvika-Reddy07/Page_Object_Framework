from selenium.webdriver.common.by import By

def click(driver, locator):
    driver.find_element(*locator).click()

def type_text(driver, locator, text):
    driver.find_element(*locator).clear()
    driver.find_element(*locator).send_keys(text)

def wait_for(driver, locator):
    return driver.find_element(*locator)