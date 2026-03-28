import time
from selenium import webdriver
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_iframe_frameborder_css")
driver.maximize_window()

driver.switch_to.frame(driver.find_element(By.XPATH,"//iframe[@id='iframeResult']")) #Parent_frame

time.sleep(5)
driver.switch_to.frame(0)  #Child_frame
driver.find_element(By.XPATH,"//a[@title='HTML Tutorial'][normalize-space()='HTML']").click()
time.sleep(5)

