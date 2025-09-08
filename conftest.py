import pytest
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.chrome.service import Service
# @pytest.fixture
# def driver():
#     options = Options()
#     options.add_argument("--start-maximized")
#     driver = webdriver.Chrome(options=options)
#     driver.get("https://softwaredelivery-dev.olympusmedical.com")
#     yield driver
#     driver.quit()

@pytest.fixture
def driver():
    #chromedriver_path = 'C:\\Users\\ferozebasha.s\\Downloads\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe'

    # Create a Service object
    #service = Service(executable_path=chromedriver_path)

    # Initialize the Chrome WebDriver
    #driver = webdriver.Chrome(service=service)
    driver = webdriver.Chrome()

    #driver.get("https://softwaredelivery-stg3.olympusmedical.com")
    driver.get("https://softwaredelivery-dev.olympusmedical.com")

    yield driver
    driver.quit()
