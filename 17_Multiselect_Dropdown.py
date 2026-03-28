import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.get("https://www.seleniumeasy.com/test/basic-select-dropdown-demo.html")
time.sleep(5)
driver.maximize_window()

dd_demo = driver.find_element(By.ID, "multi-select")
dd_multi = Select(dd_demo)

dd_multi.select_by_index(0)
dd_multi.select_by_value("New Jersey")
dd_multi.select_by_visible_text("Florida")
dd_multi.select_by_index(3)


time.sleep(5)

dd_multi.deselect_by_index(0)
dd_multi.deselect_by_value("New Jersey")
dd_multi.deselect_by_visible_text("Florida")

time.sleep(5)

dd_multi.deselect_all()

time.sleep(5)


time.sleep(5)
