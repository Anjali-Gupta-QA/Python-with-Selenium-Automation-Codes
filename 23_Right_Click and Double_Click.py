import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demo.guru99.com/test/simple_context_menu.html")
driver.maximize_window()

single_click = driver.find_element(By.XPATH,"//span[@class='context-menu-one btn btn-neutral']")
a_chains = ActionChains(driver)
time.sleep(5)
a_chains.context_click(single_click).perform()
time.sleep(10)

driver.find_element(By.XPATH,"//body").click()
time.sleep(5)

two_clicks = driver.find_element(By.XPATH,"//button[@ondblclick='myFunction()']")
a_chains = ActionChains(driver)
time.sleep(5)
a_chains.double_click(two_clicks).perform()
time.sleep(10)








