from selenium import webdriver
from selenium.webdriver.common.by import By
import time

link = "http://suninjuly.github.io/simple_form_find_task.html"

browser = webdriver.Chrome()
browser.get(link)

time.sleep(2)

browser.find_element(By.TAG_NAME, "input").send_keys("Ivan")
browser.find_element(By.NAME, "last_name").send_keys("Petrov")
browser.find_element(By.CLASS_NAME, "city").send_keys("Smolensk")
browser.find_element(By.ID, "country").send_keys("Russia")
browser.find_element(By.CSS_SELECTOR, "button.btn").click()

time.sleep(5)
browser.quit()