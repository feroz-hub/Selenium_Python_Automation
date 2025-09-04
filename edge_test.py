from selenium import webdriver
from selenium.webdriver.edge.options import Options

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Edge(options=options)
driver.get("https://www.google.com")
print("Page title is: " + driver.title)

driver.quit()


