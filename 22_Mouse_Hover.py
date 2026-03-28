import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://www.yatra.com/offer/dom/listing/domestic-flight-deals")
driver.maximize_window()

more_button = driver.find_element(By.XPATH,"//a[contains(text(),'My Account')]")

a_chains = ActionChains(driver)

time.sleep(5)

a_chains.move_to_element(more_button).perform()

time.sleep(10)

driver.find_element(By.XPATH,"//a[@title='My Bookings']").click()

time.sleep(5)






# CODE IN MORE DETAILED :



# Import webdriver module to control the browser
from selenium import webdriver

# Import By class to locate web elements (id, name, xpath, etc.)
from selenium.webdriver.common.by import By

# Import Service class to manage ChromeDriver service
from selenium.webdriver.chrome.service import Service

# Import WebDriverWait to apply explicit waits
from selenium.webdriver.support.ui import WebDriverWait

# Import expected conditions to wait for specific conditions
from selenium.webdriver.support import expected_conditions as EC

# Import ActionChains to perform mouse and keyboard actions like hover
from selenium.webdriver.common.action_chains import ActionChains

# Import ChromeDriverManager to automatically download and manage ChromeDriver
from webdriver_manager.chrome import ChromeDriverManager


# Launch Chrome browser using WebDriverManager and Service
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open the Yatra website
driver.get("https://www.yatra.com/offer/dom/listing/domestic-flight-deals")

# Maximize the browser window
driver.maximize_window()


# Create an explicit wait object with a timeout of 15 seconds
wait = WebDriverWait(driver, 15)


# Wait until the "My Account" element is visible on the page
my_account = wait.until(
    EC.visibility_of_element_located((By.XPATH, "//a[contains(text(),'My Account')]"))
)


# Create ActionChains object to perform mouse hover actions
actions = ActionChains(driver)

# Move mouse cursor over the "My Account" element
actions.move_to_element(my_account).perform()


# Wait until "My Bookings" option becomes clickable
my_bookings = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//a[@title='My Bookings']"))
)

# Click on "My Bookings"
my_bookings.click()



