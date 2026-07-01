import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

class TestRegistration(unittest.TestCase):
    
    def test_registration1(self):
        """Тест для страницы registration1.html - должен пройти успешно"""
        link = "http://suninjuly.github.io/registration1.html"
        browser = webdriver.Chrome()
        
        try:
            browser.get(link)
            
            # Заполняем обязательные поля
            browser.find_element(By.CSS_SELECTOR, "input.form-control.first[placeholder='Input your first name']").send_keys("Ivan")
            browser.find_element(By.CSS_SELECTOR, "input.form-control.second[placeholder='Input your last name']").send_keys("Ivanov")
            browser.find_element(By.CSS_SELECTOR, "input.form-control.third[placeholder='Input your email']").send_keys("123@mail.com")
            
            # Отправляем заполненную форму
            button = browser.find_element(By.CSS_SELECTOR, "button.btn")
            button.click()
            
            # Ждем загрузки страницы
            time.sleep(1)
            
            # Проверяем успешную регистрацию
            welcome_text_elt = browser.find_element(By.TAG_NAME, "h1")
            welcome_text = welcome_text_elt.text
            
            # Используем assertEqual для проверки
            self.assertEqual("Congratulations! You have successfully registered!", welcome_text, 
                           "Текст приветствия не соответствует ожидаемому")
            
        finally:
            # Закрываем браузер
            time.sleep(3)  # Небольшая задержка для визуальной проверки
            browser.quit()
    
    def test_registration2(self):
        """Тест для страницы registration2.html - должен упасть с NoSuchElementException"""
        link = "http://suninjuly.github.io/registration2.html"
        browser = webdriver.Chrome()
        
        try:
            browser.get(link)
            
            # Заполняем обязательные поля
            # На этой странице нет элемента с классом 'first', поэтому тест упадет
            browser.find_element(By.CSS_SELECTOR, "input.form-control.first[placeholder='Input your first name']").send_keys("Ivan")
            browser.find_element(By.CSS_SELECTOR, "input.form-control.second[placeholder='Input your last name']").send_keys("Ivanov")
            browser.find_element(By.CSS_SELECTOR, "input.form-control.third[placeholder='Input your email']").send_keys("123@mail.com")
            
            # Отправляем заполненную форму
            button = browser.find_element(By.CSS_SELECTOR, "button.btn")
            button.click()
            
            # Ждем загрузки страницы
            time.sleep(1)
            
            # Проверяем успешную регистрацию
            welcome_text_elt = browser.find_element(By.TAG_NAME, "h1")
            welcome_text = welcome_text_elt.text
            
            # Используем assertEqual для проверки
            self.assertEqual("Congratulations! You have successfully registered!", welcome_text, 
                           "Текст приветствия не соответствует ожидаемому")
            
        finally:
            # Закрываем браузер
            time.sleep(3)  # Небольшая задержка для визуальной проверки
            browser.quit()

if __name__ == "__main__":
    # Запускаем тесты с verbosity=2 для более подробного вывода
    unittest.main(verbosity=2)