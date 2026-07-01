from selenium import webdriver
from selenium.webdriver.common.by import By
import time

try: 
    link = "http://suninjuly.github.io/registration1.html" #Тест падает с ошибкой NoSuchElementException http://suninjuly.github.io/registration2.html
    browser = webdriver.Chrome()
    browser.get(link)

    # Заполняет обязательные поля
    browser.find_element(By.CSS_SELECTOR, "input.form-control.first[placeholder='Input your first name']").send_keys("Ivan")
    browser.find_element(By.CSS_SELECTOR, "input.form-control.second[placeholder='Input your last name']").send_keys("Ivanov")
    browser.find_element(By.CSS_SELECTOR, "input.form-control.third[placeholder='Input your email']").send_keys("123@mail.com")
  
    # Отправляем заполненную форму
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

    # Проверяем, что смогли зарегистрироваться
    # ждем загрузки страницы
    time.sleep(1)

    # находим элемент, содержащий текст
    welcome_text_elt = browser.find_element(By.TAG_NAME, "h1")
    # записываем в переменную welcome_text текст из элемента welcome_text_elt
    welcome_text = welcome_text_elt.text

    # с помощью assert проверяем, что ожидаемый текст совпадает с текстом на странице сайта
    assert "Congratulations! You have successfully registered!" == welcome_text

finally:
    # ожидание чтобы визуально оценить результаты прохождения скрипта
    time.sleep(10)
    # закрываем браузер после всех манипуляций
    browser.quit()