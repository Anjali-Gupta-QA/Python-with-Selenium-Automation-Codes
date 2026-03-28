import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://secure.yatra.com/social/common/yatra/signin.html")

driver.maximize_window()


driver.find_element(By.LINK_TEXT,"Terms of Service").click()

driver.find_element(By.PARTIAL_LINK_TEXT,"Terms of").click()

time.sleep(5)
