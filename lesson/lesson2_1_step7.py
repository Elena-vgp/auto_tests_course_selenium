from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import time

browser = webdriver.Chrome()
browser.get("http://suninjuly.github.io/get_attribute.html")

# Считываем x и вычисляем функцию
chest = browser.find_element(By.ID, "treasure")
x = int(chest.get_attribute("valuex"))
result = str(math.log(abs(12 * math.sin(x))))

# Заполняем форму
browser.find_element(By.ID, "answer").send_keys(result)
browser.find_element(By.ID, "robotCheckbox").click()
browser.find_element(By.ID, "robotsRule").click()
browser.find_element(By.CSS_SELECTOR, "button.btn").click()

time.sleep(5)
browser.quit()