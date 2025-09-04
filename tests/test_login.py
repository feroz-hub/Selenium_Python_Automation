import csv
import pytest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from pages.login_page import LoginPage
from pages.home_page import HomePage
# Load test data from CSV
def load_test_data():
    with open("login_test_data.csv", newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        return [(row['username'], row['password'], row['expected']) for row in reader]

# Parameterized test using CSV data
@pytest.mark.parametrize("username,password,expected", load_test_data())
def test_login(driver, username, password, expected):
    login = LoginPage(driver)
    login.enter_username(username)
    login.enter_password(password)
    login.click_next()

    if expected == "success":

        WebDriverWait(driver, 10).until(
            EC.title_contains("Olympus Medical Software Delivery")
        )
        home = HomePage(driver)
        home.sign_out()

        # Optional: Verify redirection to login page
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "signInName"))
        )
        assert driver.find_element(By.ID, "signInName").is_displayed()

        assert "Olympus Medical Software Delivery" in driver.title
    elif expected == "error":
        error_text = login.get_error_message()
        assert "Your account or password is incorrect" in error_text

    elif expected == "invalid_format":
        email_field = driver.find_element(By.ID, "signInName")
        driver.find_element(By.ID, "password").click()  # Trigger blur
        validation_message = driver.execute_script("return arguments[0].validationMessage;", email_field)
        assert "@" in validation_message or "Please include an '@'" in validation_message
def test_sign_out(driver):
    login = LoginPage(driver)
    home = HomePage(driver)

    login.login("valid_user", "valid_pass")  # You can reuse login logic
    home.sign_out(  )

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "signInName"))
    )
    assert driver.find_element(By.ID, "signInName").is_displayed()