#CODE:1__First Way

import time
from selenium import webdriver
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.snapdeal.com/products/mobiles?sort=plrty#bcrumbLabelId:676")
driver.maximize_window()

element_1 = driver.find_element(By.XPATH,"//a[@class='price-slider-scroll left-handle ui-slider-handle ui-state-default ui-corner-all hashAdded']")

element_2 = driver.find_element(By.XPATH,"//a[@class='price-slider-scroll right-handle ui-slider-handle ui-state-default ui-corner-all hashAdded']")

ActionChains(driver).drag_and_drop_by_offset(element_1, 90, 0).perform()

time.sleep(5)



















