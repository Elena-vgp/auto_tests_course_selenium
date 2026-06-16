from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import time

browser = webdriver.Chrome()
try:
    browser.get("http://suninjuly.github.io/alert_accept.html")

    browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    alert = browser.switch_to.alert
    alert.accept()

    #Решение задачи
    x = int(browser.find_element(By.ID, "input_value").text)
    result = str(math.log(abs(12 * math.sin(x))))
    browser.find_element(By.ID, "answer").send_keys(result)
    #Нажимаем на кнопку
    browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    print(browser.switch_to.alert.text)    

finally:
    time.sleep(5)
    browser.quit()    