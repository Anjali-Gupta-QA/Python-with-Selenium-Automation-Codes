from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://practice.expandtesting.com/upload?utm_source=chatgpt.com#google_vignette")

driver.maximize_window()
driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")

upload = driver.find_element(By.ID,"fileInput")

upload.send_keys(r"C:\Users\91988\Documents\Sample_File_Upload.txt")

driver.find_element(By.XPATH,'//button[@type="submit"]').click()

time.sleep(3)

driver.quit()