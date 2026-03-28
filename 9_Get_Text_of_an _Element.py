# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By

# driver = webdriver.Chrome()


from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://secure.yatra.com/social/common/yatra/register")

driver.maximize_window()


text1 = driver.find_element(By.XPATH,"//div[@id='login-form-container']//p[@class='main-title'][normalize-space()='Welcome to Yatra!']").text
print(text1)

text2 = driver.find_element(By.LINK_TEXT,"Master User Agreement.").text
print(text2)

time.sleep(25)
