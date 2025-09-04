import pytest
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Edge(options=options)
    driver.get("https://softwaredelivery-dev.olympusmedical.com")
    yield driver
    driver.quit()

def test_valid_login(driver):
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "signInName"))
    ).send_keys("48200010.olympusssa.onmicrosoft.com@amer.teams.ms")

    driver.find_element(By.ID, "password").send_keys("9xFXgZQR@kdgj")
    driver.find_element(By.ID, "next").click()

    WebDriverWait(driver, 10).until(
        EC.title_contains("Olympus Medical Software Delivery")
    )
    assert "Olympus Medical Software Delivery" in driver.title

def test_invalid_password(driver):
    # Step 1: Enter valid username and wrong password
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "signInName"))
    ).send_keys("48200010.olympusssa.onmicrosoft.com@amer.teams.ms")

    driver.find_element(By.ID, "password").send_keys("wrong_password")
    driver.find_element(By.ID, "next").click()

    # Step 2: Wait for error message <p> to appear
    error_element = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//p[contains(text(), 'Your account or password is incorrect')]"))
    )

    # Step 3: Capture and assert the error message
    error_text = error_element.text
    print("Captured error message:", error_text)

    assert "Your account or password is incorrect" in error_text

def test_invalid_username(driver):
    # Step 1: Enter invalid username and valid password
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "signInName"))
    ).send_keys("48200011.olympusssa.onmicrosoft.com@amer.teams.ms")

    driver.find_element(By.ID, "password").send_keys("9xFXgZQR@kdgj")
    driver.find_element(By.ID, "next").click()

    # Step 2: Wait for error message <p> to appear
    error_element = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//p[contains(text(), 'Your account or password is incorrect')]"))
    )

    # Step 3: Capture and assert the error message
    error_text = error_element.text
    print("Captured error message:", error_text)

    assert "Your account or password is incorrect" in error_text
def test_invalid_email_format(driver):
    # Step 1: Enter invalid email
    email_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "signInName"))
    )
    email_field.clear()
    email_field.send_keys("username")  # Invalid email without '@'

    # Step 2: Trigger validation (e.g., by clicking password field or submit)
    driver.find_element(By.ID, "password").click()

    # Step 3: Use JavaScript to check validity and get validation message
    is_valid = driver.execute_script("return arguments[0].checkValidity();", email_field)
    validation_message = driver.execute_script("return arguments[0].validationMessage;", email_field)

    print("Is valid:", is_valid)
    print("Validation message:", validation_message)

    # Step 4: Assert the validation message
    assert not is_valid
    assert "Please include an '@' in the email address" in validation_message