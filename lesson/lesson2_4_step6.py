from selenium import webdriver
from selenium.webdriver.common.by import By
import time

browser = webdriver.Chrome()
browser.get("http://suninjuly.github.io/cats.html")

try:
    time.sleep(1)
    browser.find_element(By.ID, "button")

finally:
    time.sleep(5)
    browser.quit()