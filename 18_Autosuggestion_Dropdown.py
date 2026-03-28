
# Code : 1
# By using enter key (Simple)


import time
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.yatra.com/")
driver.maximize_window()

depart_from = driver.find_element(By.XPATH,"//input[@id='input-with-icon-adornment']")
depart_from.click()

time.sleep(5)

depart_from.send_keys("New Delhi")

time.sleep()

depart_from.send_keys(Keys.ENTER)

time.sleep(5)




# Code : 2
# In this automation code we are selecting "India" from a AutoSuggestive Dynamic Dropdown by using for searchengine/loop/if/break



# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
# driver.maximize_window()
#
# driver.find_element(By.ID,"autosuggest").send_keys("ind")
#
# time.sleep(3)
#
# countries = driver.find_elements(By.CSS_SELECTOR,"li[class='ui-menu-item'] a")
# print(len(countries))
#
#
#
# #used for loop to select India
#
# for country in countries:
#     if country.text == "India":
#         country.click()
#         break
#
# #Here we are validating the text India in 2 ways
#
# #print(driver.find_element(By.ID,"autosuggest").text) ## This is traditional selenium text method so it will not work. This line of code will not print the text or India because it is a autosuggested dynamic dropdown. This type of dropdown will not print text.
#
# print(driver.find_element(By.ID,"autosuggest").get_attribute("value"))  # So instead of using traditional selenium text method, we are using to retrieve that attribute called value. This will work and will print the text India
#
# #assert driver.find_element(By.ID,"autosuggest").get_attribute("value") == "India" #This will print true because the value matching with India
#
# #assert driver.find_element(By.ID,"autosuggest").get_attribute("value") == "BASIndia" #This will print False because the value does not match
#
#
#
# time.sleep(8)