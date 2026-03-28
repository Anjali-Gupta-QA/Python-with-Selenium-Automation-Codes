# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.get("http://training.openspan.com/login")
#
# driver.maximize_window()
#
# demo_username = driver.find_element(By.XPATH,"//input[@id='user_name']").send_keys("Anjali")
# demo_password = driver.find_element(By.XPATH,"//input[@id='user_pass']").send_keys("Pa")
#
# demo_signin = driver.find_element(By.XPATH,"//input[@id='login_button']").is_enabled()
# print(demo_signin)
#
# time.sleep(5)


from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("http://training.openspan.com/login")

driver.maximize_window()

demo_username = driver.find_element(By.XPATH,"//input[@id='user_name']").send_keys("Anjali")
demo_password = driver.find_element(By.XPATH,"//input[@id='user_pass']").send_keys("Pa")

demo_signin = driver.find_element(By.XPATH,"//input[@id='login_button']").is_enabled()
print(demo_signin)

time.sleep(5)