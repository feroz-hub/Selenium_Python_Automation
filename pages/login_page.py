from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def enter_username(self, username):
        self.wait.until(EC.presence_of_element_located((By.ID, "signInName"))).send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(By.ID, "password").send_keys(password)

    def click_next(self):
        self.driver.find_element(By.ID, "next").click()

    def click_cancel(self):
        self.driver.find_element(By.ID, "cancel").click()
    def get_error_message(self):
        error_element = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//p[contains(text(), 'Your account or password is incorrect')]"))
        )
        return error_element.text

    def get_email_validation_message(self):
        email_field = self.driver.find_element(By.ID, "signInName")
        return self.driver.execute_script("return arguments[0].validationMessage;", email_field)