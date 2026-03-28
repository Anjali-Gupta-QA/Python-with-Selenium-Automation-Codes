import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

#driver = webdriver.Chrome()  #this line we use in case of not using manually downloaded chrome driver #This will invoke chrome browser #Chrome driver service plays a role as middle man in invoking chrome browser.
#here this "driver" is object which is having the life of entire chrome browser control sitting in this object

driver.get("https://rahulshettyacademy.com")

driver.maximize_window() #This is to maximize the screen

#driver.title #This is to get the title of the page

print(driver.title)  #This is to print the title of the page

print(driver.current_url)  #this is to get the current url and print the current url

time.sleep(5)





