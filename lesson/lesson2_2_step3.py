from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

browser = webdriver.Chrome()
try:
    browser.get("https://suninjuly.github.io/selects2.html")

    # Считываем числа и вычисляем сумму
    x = int(browser.find_element(By.ID, "num1").text)
    y = int(browser.find_element(By.ID, "num2").text)
    result = str(x + y)
    print(f"Сумма чисел: {result}")  # Для отладки

    # Находим выпадающий список и выбираем нужную опцию по ТЕКСТУ
    select = Select(browser.find_element(By.TAG_NAME, "select"))
    select.select_by_value(result)  # ИЛИ select.select_by_visible_text(result)
    
    # Или можно найти опцию напрямую:
    # browser.find_element(By.CSS_SELECTOR, f"option[value='{result}']").click()

    # Нажимаем кнопку Submit
    submit_button = browser.find_element(By.CSS_SELECTOR, ".btn.btn-default")
    submit_button.click()

    # Даем время для появления результата
    time.sleep(5)
    
finally:
    time.sleep(5)
    browser.quit()