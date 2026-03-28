from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://practice.expandtesting.com/upload?utm_source=chatgpt.com#google_vignette")

driver.maximize_window()
time.sleep(10)

#Scrolling till the down or footer or bottom
driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")

time.sleep(10)

# Scroll to top
driver.execute_script("window.scrollTo(0, 0)")


###################################################################

#Scroll by Pixels
#Scroll down (or up) by a specific number of pixels using JavaScript.

driver.execute_script("window.scrollBy(0, 500)")  # Scroll down by 500 pixels
driver.execute_script("window.scrollBy(0, -500)") # Scroll up by 500 pixels



#####################################################################



#Scroll Using Actions Class (Mouse Wheel Simulation)
#You can simulate scroll actions using ActionChains (less used, but helpful for simulating real user scrolls).

from selenium.webdriver.common.action_chains import ActionChains

actions = ActionChains(driver)
actions.scroll_by_amount(0, 500).perform()  # Scroll down by 500px

#Scroll to an Element (until it’s visible)
#Useful when you need to bring a specific element into view.

element = driver.find_element(By.ID, 'footer')
driver.execute_script("arguments[0].scrollIntoView();", element)


time.sleep(10)

