# CODE : 1
# Tag Name : "a"

# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.get("https://www.yatra.com/")
#
# driver.maximize_window()
#
#
# lista = driver.find_elements(By.TAG_NAME,"a")
# print(len(lista))
#
# time.sleep(5)




# CODE : 2
# Tag Name : "input"

# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.get("https://www.yatra.com/")
#
# driver.maximize_window()
#
#
# lista = driver.find_elements(By.TAG_NAME,"input")
# print(len(lista))
#
# time.sleep(5)



# CODE : 3
# Tag Name : "a"
# By using for loop


from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://www.yatra.com/")

driver.maximize_window()


list = driver.find_elements(By.TAG_NAME,"a")
print(len(list))

for i in list :
    print(i.text)

time.sleep(5)