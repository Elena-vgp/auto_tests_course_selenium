from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import time

browser = webdriver.Chrome()
try:
    browser.get("http://suninjuly.github.io/redirect_accept.html")

    browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    #Переключение на новую вклдадку
    browser.switch_to.window(browser.window_handles[1])
    
    #Решение задачи
    x = int(browser.find_element(By.ID, "input_value").text)
    result = str(math.log(abs(12 * math.sin(x))))
    browser.find_element(By.ID, "answer").send_keys(result)

    #Нажимаем на кнопку
    browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
       

finally:
    time.sleep(5)
    browser.quit()    