# Code : 1 ----> Check Box and is_selected() method


import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
time.sleep(5)
driver.maximize_window()

driver.find_element(By.XPATH,"//input[@id='checkBoxOption1']").click()

time.sleep(5)

driver.find_element(By.XPATH,"//input[@id='checkBoxOption1']").click()

check_box = driver.find_element(By.XPATH,"//input[@id='checkBoxOption1']").is_selected()
print(check_box)

time.sleep(5)

