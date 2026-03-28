import time
from selenium import webdriver
#from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/js/tryit.asp?filename=tryjs_prompt")
driver.maximize_window()

driver.switch_to.frame("iframeResult")

driver.find_element(By.XPATH,"//button[normalize-space()='Try it']").click()
time.sleep(5)
driver.switch_to.alert.accept()
time.sleep(5)

driver.find_element(By.XPATH,"//button[normalize-space()='Try it']").click()
time.sleep(5)
driver.switch_to.alert.dismiss()

time.sleep(5)

driver.find_element(By.XPATH,"//button[normalize-space()='Try it']").click()
time.sleep(5)
print(driver.switch_to.alert.text)
time.sleep(10)
driver.switch_to.alert.send_keys("RCV Academy")
time.sleep(10)
Alert(driver).accept()



time.sleep(5)
