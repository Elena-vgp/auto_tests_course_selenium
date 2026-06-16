from selenium import webdriver
from selenium.webdriver.common.by import By
import time

link = "http://suninjuly.github.io/find_xpath_form"

browser = webdriver.Chrome()
browser.get(link)

time.sleep(2)

browser.find_element(By.XPATH, "//input[@name='first_name']").send_keys("Ivan")
browser.find_element(By.XPATH, "//input[@name='last_name']").send_keys("Petrov")
browser.find_element(By.XPATH, "//input[@class='form-control city']").send_keys("Smolensk")
browser.find_element(By.XPATH, "//input[@id='country']").send_keys("Russia")
browser.find_element(By.XPATH, "/html/body/div[1]/form/div[6]/button[3]").click()  

time.sleep(5)
browser.quit()