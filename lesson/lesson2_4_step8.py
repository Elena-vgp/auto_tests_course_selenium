from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import math
import time

def calc(x):
    return str(math.log(abs(12 * math.sin(x))))

browser = webdriver.Chrome()
try:
    browser.get("http://suninjuly.github.io/explicit_wait2.html")
    
    # Ждём, пока цена не станет $100 (таймаут 12 секунд, но может потребоваться больше)
    price_element = (By.ID, "price")
    WebDriverWait(browser, 12).until(
        EC.text_to_be_present_in_element(price_element, "$100")
    )
    
    # Нажимаем кнопку "Book"
    book_button = browser.find_element(By.ID, "book")
    book_button.click()
    
    # Решаем математическую задачу
    x_element = browser.find_element(By.ID, "input_value")
    x = int(x_element.text)
    result = calc(x)
    
    # Вводим ответ
    answer_field = browser.find_element(By.ID, "answer")
    answer_field.send_keys(result)
    
    # Нажимаем кнопку отправки
    submit_button = browser.find_element(By.ID, "solve")
    submit_button.click()
    
    # Даём время для появления alert с результатом
    time.sleep(2)
    
    # Получаем число из alert (оно и будет ответом для задания)
    alert = browser.switch_to.alert
    alert_text = alert.text
    print("Число для отправки:", alert_text)
    
    # Принимаем alert
    alert.accept()
    
finally:
    time.sleep(3)
    browser.quit()