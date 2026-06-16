from selenium import webdriver
from selenium.webdriver.common.by import By
import os
import time

browser = webdriver.Chrome()
try:
    browser.get("http://suninjuly.github.io/file_input.html")

    #Заполнение полей
    browser.find_element(By.NAME, "firstname").send_keys("Ivan")
    browser.find_element(By.NAME, "lastname").send_keys("Petrov")
    browser.find_element(By.NAME, "email").send_keys("user@example.com")

    #Загрузка файла
    current_dir = os.path.abspath(os.path.dirname(__file__))
    file_path = os.path.join(current_dir, 'file.txt')
    file_input = browser.find_element(By.NAME, "file")
    file_input.send_keys(file_path)

    #Нажимаем на кнопку
    browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
finally:
    time.sleep(5)
    browser.quit()