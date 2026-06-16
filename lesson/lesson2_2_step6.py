from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import time

browser = webdriver.Chrome()
try:
    browser.get("http://suninjuly.github.io/execute_script.html")

    # Считываем числа и вычисляем сумму
    x = int(browser.find_element(By.ID, "input_value").text)
    result = str(math.log(abs(12 * math.sin(x))))
    browser.find_element(By.ID, "answer").send_keys(result)
    # Прокручиваем до чекбокса
    checkbox = browser.find_element(By.ID, "robotCheckbox")
    browser.execute_script("arguments[0].scrollIntoView(true);", checkbox)
    time.sleep(0.3)
    checkbox.click()
    
    # Прокручиваем до радиокнопки (она может быть ниже)
    radio = browser.find_element(By.ID, "robotsRule")
    browser.execute_script("arguments[0].scrollIntoView(true);", radio)
    time.sleep(0.3)
    radio.click()
    
    # Прокручиваем до кнопки
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    browser.execute_script("arguments[0].scrollIntoView(true);", button)
    time.sleep(0.3)
    button.click()

finally:
    time.sleep(5)
    browser.quit()