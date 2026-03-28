import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/howto/howto_js_toggle_hide_show.asp")

driver.maximize_window()

toggle_first_time = driver.find_element(By.XPATH,"//div[@id='myDIV']").is_displayed()
print(toggle_first_time)


driver.find_element(By.XPATH,"//button[@class='ws-btn w3-hover-black w3-dark-grey']").click()


toggle_second_time = driver.find_element(By.XPATH,"//div[@id='myDIV']").is_displayed()
print(toggle_second_time)

time.sleep(5)
