from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import time

browser = webdriver.Chrome()
browser.get("https://suninjuly.github.io/math.html")

# Считываем x и вычисляем функцию
x = int(browser.find_element(By.ID, "input_value").text)
result = str(math.log(abs(12 * math.sin(x))))

# Заполняем форму
browser.find_element(By.ID, "answer").send_keys(result)
browser.find_element(By.ID, "robotCheckbox").click()
browser.find_element(By.ID, "robotsRule").click()
browser.find_element(By.CSS_SELECTOR, "button.btn").click()

# Получаем результат
time.sleep(5)
alert = browser.switch_to.alert
print(f"Ответ: {alert.text.split()[-1]}")
alert.accept()

time.sleep(5)
browser.quit()