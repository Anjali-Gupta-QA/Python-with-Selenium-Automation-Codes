import time
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.yatra.com/")
driver.maximize_window()

parent_handle = driver.current_window_handle
print(parent_handle)

time.sleep(5)


driver.find_element(By.XPATH,"//span[normalize-space()='Claim your Covid Refund']").click()

all_handles = driver.window_handles
print(all_handles)


for child_handle in all_handles :
    if child_handle != parent_handle :
        driver.switch_to.window(child_handle)
        break

driver.find_element(By.XPATH,"//button[@id='login-continue-btn']").click()
time.sleep(5)
#driver.close()
#time.sleep(5)



driver.switch_to.window(parent_handle)
print(parent_handle)
time.sleep(5)
driver.find_element(By.XPATH,"//span[normalize-space()='Claim your Covid Refund']").click()

time.sleep(5)



# Main Code for Window Handle : Here handling the first landed window that is google.com and second window that is wikipedia and then again switching back to the first window


from selenium import webdriver
import time

# Step 1: Open browser
driver = webdriver.Chrome()

# Step 2: Open the first website
driver.get("https://www.google.com")
print("First window title:", driver.title)

# Step 3: Open a new tab/window
driver.execute_script("window.open('https://www.wikipedia.org');")

# Step 4: Get all window handles
handles = driver.window_handles   # returns a list of open windows/tabs

# Step 5: Switch to the second tab
driver.switch_to.window(handles[1])
print("Second window title:", driver.title)

# Step 6: Wait a few seconds
time.sleep(3)



############################################################@####################
# driver.switch_to.window(handles[1])
# print("Second window title:", driver.service) ###########
# #driver.execute_script("window.open("https://www.wikipedia.org")")
# handles = driver.window_handles #### return a list of open windows/tabs
# driver.switch_to.window(handles[1])
# print("Second window title:", driver.title) ###########
# driver.find_element(driver.switch_to.window(handles[1]))
# #window_handles
# handles = driver.switch_to.window(handles2)
# handles = driver.find_element(By.XPATH,"Open Window")
# handles = driver.switch_to.window(handles3)
# handles = driver.find_element(By.CSS_SELECTOR,"Open Window")
# handles = driver.switch_to.window(handles4)
# handles = driver.find_element(By.ID."Open Window")
# driver.find_element(By.LINK_TEXT, "Open Window").click()

################################################################################

# Step 7: Switch back to the first tab
driver.switch_to.window(handles[0])
print("Back to first window:", driver.title)


# Step 8: Close browser
driver.quit()



#More Simple Code With Lambda:

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time

# Step 1: Open browser
driver = webdriver.Chrome()
driver.maximize_window()

# Step 2: Open the first website
driver.get("https://www.google.com")
print("First window title:", driver.title)

# Store parent window handle
parent_window = driver.current_window_handle

# Step 3: Open a new tab/window
driver.execute_script("window.open('https://www.wikipedia.org');")

# Step 4: Wait until new window opens
WebDriverWait(driver, 10).until(
    lambda d: len(d.window_handles) > 1
)

# Step 5: Get all window handles
handles = driver.window_handles

# Step 6: Switch to the second tab (child window)
for handle in handles:
    if handle != parent_window:
        driver.switch_to.window(handle)
        break

print("Second window title:", driver.title)

# Step 7: Wait a few seconds (demo purpose)
time.sleep(3)

# Step 8: Switch back to the first tab
driver.switch_to.window(parent_window)
print("Back to first window:", driver.title)

# Step 9: Close browser
driver.quit()



# Without Lambda :


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Step 1: Open browser
driver = webdriver.Chrome()
driver.maximize_window()

# Step 2: Open the first website
driver.get("https://www.google.com")
print("First window title:", driver.title)

# Store parent window handle
parent_window = driver.current_window_handle

# Step 3: Open a new tab/window
driver.execute_script("window.open('https://www.wikipedia.org');")

# Step 4: Wait until number of windows becomes 2
WebDriverWait(driver, 10).until(
    EC.number_of_windows_to_be(2)
)

# Step 5: Get all window handles
handles = driver.window_handles

# Step 6: Switch to the child window
for handle in handles:
    if handle != parent_window:
        driver.switch_to.window(handle)
        break

print("Second window title:", driver.title)

# Step 7: Wait a few seconds (demo purpose)
time.sleep(3)

# Step 8: Switch back to the parent window
driver.switch_to.window(parent_window)
print("Back to first window:", driver.title)

# Step 9: Close browser
driver.quit()
