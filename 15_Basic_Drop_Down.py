#Incomplete code

# Code : 1 ----> Basic Dropdown


import time
from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()
driver.get("https://www.salesforce.com/in/form/signup/freetrial-salesforce-starter/?d=jumbo1-btn-ft")
time.sleep(5)
driver.maximize_window()

dropdown = driver.find_element(By.NAME,"UserTitle")

dd = selec


#dd.select_by_index(1)




