from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Setup Edge options
options = Options()
options.add_argument("--start-maximized")

# Launch Edge browser
driver = webdriver.Edge(options=options)

# Step 1: Open the login page
driver.get("https://softwaredelivery-dev.olympusmedical.com")  # Replace with actual login URL


# Wait up to 10 seconds for the element to appear
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "signInName"))
).send_keys("48200010.olympusssa.onmicrosoft.com@amer.teams.ms")
driver.find_element(By.ID, "password").send_keys("9xFXgZQR@kdgj")

# Step 3: Click the login button
driver.find_element(By.ID, "next").click()

# Optional: Wait and verify login success
import time
time.sleep(3)
print("Logged in. Current page title:", driver.title)

# Close browser
driver.quit()