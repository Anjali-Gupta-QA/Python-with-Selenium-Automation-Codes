import time

from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://training.rcvacademy.com")

print(driver.current_url)

time.sleep(5)
driver.back()
time.sleep(5)

driver.forward()
time.sleep(5)

driver.refresh()
time.sleep(5)

driver.maximize_window()
time.sleep(5)

print(driver.title)  #This is to print the title of the page
time.sleep(5)

driver.maximize_window()
time.sleep(5)

driver.minimize_window()
time.sleep(5)

driver.fullscreen_window()
time.sleep(5)

driver.close()
time.sleep(5)

driver.quit()

time.sleep(5)
