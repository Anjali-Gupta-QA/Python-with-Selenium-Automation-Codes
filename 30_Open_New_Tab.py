# CODE : 1  This code first opening a browser with www.google.com and opening a new tab with wikipedia site
# switching to it while print the title of the tab

# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# import time
#
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
#
# # Launch browser
# # Open a website
# driver.get("https://www.google.com")
#
# # Open a new tab using JavaScript
# driver.execute_script("window.open('https://www.wikipedia.org', '_blank');")
#
# # Switch to the new tab
# driver.switch_to.window(driver.window_handles[1])
#
# print("Current Tab Title:", driver.title)
#
# time.sleep(3)
# driver.quit()





# CODE : 2 Here opening a chrome browser with www.google.com and simply open a new tab

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

time.sleep(3)

driver.get("https://www.google.com")

time.sleep(3)

# Open a new tab using JavaScript
driver.execute_script("window.open('');")

time.sleep(3)

# Switch to the new tab
driver.switch_to.window(driver.window_handles[1])

time.sleep(3)

# Switch back to the first tab
driver.switch_to.window(driver.window_handles[0])

time.sleep(3)
driver.quit()

