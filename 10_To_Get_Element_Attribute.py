from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))


driver.get("https://yatra.com")

driver.maximize_window()


attribute_type = driver.find_element(By.XPATH,"//button[@type='button']").get_attribute("type")
print(attribute_type)

time.sleep(5)



# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.get("https://yatra.com")
#
# driver.maximize_window()
#
#
# attribute_type = driver.find_element(By.XPATH,"//button[@type='button']").get_attribute("type")
# print(attribute_type)
#
#
#
# time.sleep(5)
