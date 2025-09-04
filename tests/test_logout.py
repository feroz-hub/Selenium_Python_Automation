from pages.login_page import LoginPage
from pages.home_page import HomePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.screenshot import take_screenshot
import csv
import pytest
import sys
import os
def load_test_data():
    with open("logout_test_data.csv", newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        return [(row['username'], row['password'], row['expected']) for row in reader]
@pytest.mark.parametrize("username,password,expected", load_test_data())
def test_sign_out(driver, username, password, expected):
    login = LoginPage(driver)
    login.enter_username(username)
    login.enter_password(password)
    take_screenshot(driver, "before_click_next.png")
    login.click_next()
    take_screenshot(driver, "after_click_next.png")

    if expected == "success":
        WebDriverWait(driver, 10).until(
            EC.title_contains("Olympus Medical Software Delivery")
        )
        take_screenshot(driver, "after_login.png")
        home = HomePage(driver)
        take_screenshot(driver, "before_sign_out.png")
        home.sign_out()
        take_screenshot(driver, "after_sign_out.png")
        # Optional: Verify redirection to login page
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "signInName"))
        )
        assert driver.find_element(By.ID, "signInName").is_displayed()
        take_screenshot(driver, "login_page.png")
        assert "Sign up or sign in" in driver.title