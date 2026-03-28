# Code : 1 ----> Radio button and is_selected() method


import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
time.sleep(5)
driver.maximize_window()


#####driver.find_element(By.XPATH,"//input[@value='radio1']").click()

time.sleep(5)

driver.find_element(By.XPATH,"//input[@value='radio2']").click()

radio_button = driver.find_element(By.XPATH,"//input[@value='radio1']").is_selected()
print(radio_button)

time.sleep(5)


############################################################################P



import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
time.sleep(5)
driver.maximize_window()

driver.find_element(By.ID,"openwindow").click()

time.sleep(5)