#Code : 1 #Simple one # This is hard code way

# import time
# from selenium import webdriver
# from selenium.webdriver import Keys
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.get("https://www.yatra.com/")
# driver.maximize_window()
#
# driver.find_element(By.XPATH,"//div[@class='css-w7k25o']").click()
# time.sleep(5)
#
# depart_date = driver.find_element(By.XPATH,"//div[@aria-label='Choose Thursday, April 24th, 2025']//span[@aria-label='MAHA SHIVARATHIRI']").click()
# print(depart_date)
# time.sleep(5)
#
# driver.find_element(By.XPATH,"//span[@class='css-xf2jy5']").click()
# time.sleep(5)
#
# return_date = driver.find_element(By.XPATH,"//div[@aria-label='Choose Friday, April 25th, 2025']//span[contains(@class,'custom-day-content')][contains(text(),'₹5,552')]").click()
# print(return_date)
# time.sleep(5)
#




#Code : 2 # Selecting date with the help of for loop

#import time
# from selenium import webdriver
# from selenium.webdriver import Keys
# from selenium.webdriver.common.by import By

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))


driver.get("https://www.yatra.com/")
time.sleep(4)

driver.maximize_window()

time.sleep(5)


driver.find_element(By.XPATH, "//img[@alt='cross']").click()
time.sleep(10)
all_dates = driver.find_elements(By.XPATH,"//div[@id='monthWrapper']//tbody//td[@class!='inActiveTD']")

time.sleep(5)
for date in all_dates :
    if date.get_attribute("data-date") == "24/04/2025":
        time.sleep(5)
        date.click()
        time.sleep(5)
        break




# CODE : 3 Simple Code


from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

# Step 1: Setup Chrome driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Step 2: Open website with date picker
driver.get("https://www.seleniumeasy.com/test/bootstrap-date-picker-demo.html")
driver.maximize_window()
time.sleep(2)

# Step 3: Click on the date input field to open the calendar
date_box = driver.find_element(By.XPATH, "//input[@placeholder='dd/mm/yyyy']")
date_box.click()
time.sleep(1)

# Step 4: Click directly on a date (for example, the 15th)
driver.find_element(By.XPATH, "//td[@class='day' and text()='15']").click()
time.sleep(2)

# Step 5: Close the browser
driver.quit()



# CODE : 4  Code using for loop


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Step 1: Setup Chrome driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Step 2: Open a demo site with a calendar
driver.get("https://www.seleniumeasy.com/test/bootstrap-date-picker-demo.html")
driver.maximize_window()
time.sleep(2)

# Step 3: Open the date picker
date_box = driver.find_element(By.XPATH, "//input[@placeholder='dd/mm/yyyy']")
date_box.click()
time.sleep(1)

# Step 4: Use a simple for loop to find and click a date (e.g., 15)
all_dates = driver.find_elements(By.XPATH, "//td[@class='day']")

for date in all_dates:
    if date.text == "15":    # Choose your date here
        date.click()
        break                 # Stop the loop once the date is clicked

time.sleep(2)
driver.quit()

