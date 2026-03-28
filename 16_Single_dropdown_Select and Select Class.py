import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.select import Select

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))


# driver = webdriver.Chrome()
driver.get("https://www.salesforce.com/in/form/signup/freetrial-salesforce-starter/?d=jumbo1-btn-ft")
time.sleep(5)
driver.maximize_window()

dropdown = driver.find_element(By.NAME, "UserTitle")
dd = Select(dropdown)

dd.select_by_index(1)

dd.select_by_visible_text("Marketing / PR Manager")

dd.select_by_value("CxO_General_Manager_AP")

time.sleep(5)


