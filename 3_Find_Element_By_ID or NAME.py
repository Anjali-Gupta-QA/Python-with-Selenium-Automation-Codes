import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://secure.yatra.com/social/common/yatra/signin.html")

driver.maximize_window()

print(driver.title)  #This is to print the title of the page
print(driver.current_url)  #this is to get the current url and print the current url

driver.find_element(By.ID,"login-input").send_keys('anjalipuja1992@gmail.com')
driver.find_element(By.NAME,"login-input").send_keys('anjalipuja1992@gmail.com')
time.sleep(5)

