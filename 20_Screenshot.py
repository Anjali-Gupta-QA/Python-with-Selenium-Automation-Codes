
# Code : 1 Chrome

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

import time

# Step 1: Setup Chrome driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://secure.yatra.com/social/common/yatra/signin.htm")
driver.maximize_window()

f = (driver.find_element(By.XPATH,"//button[@id='login-continue-btn']"))
f.click()

f.screenshot(".\\test_A1.png")
time.sleep(5)

driver.get_screenshot_as_file(".\\error_A1.png")

driver.save_screenshot(".\\test_A2.png")

# Take full page screenshot using Chrome DevTools Protocol
screenshot = driver.get_screenshot_as_file("full_page1.png")
print("Screenshot saved as full_page1.png")



