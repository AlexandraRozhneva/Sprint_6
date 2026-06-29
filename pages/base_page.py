import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import logging

logger = logging.getLogger(__name__)

class BasePage:
    """Базовый класс для всех страниц с общими методами"""
    
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait
    
    @allure.step("Клик по элементу: {locator}")
    def click_element(self, locator):
        """Клик по элементу с использованием JavaScript"""
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", element)
        logger.info(f"Клик по элементу выполнен")
    
    @allure.step("Ожидание видимости элемента: {locator}")
    def wait_for_element_visible(self, locator):
        """Ожидание видимости элемента"""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        logger.info(f"Элемент видим")
        return element
    
    @allure.step("Ожидание присутствия элемента в DOM: {locator}")
    def wait_for_element_present(self, locator):
        """Ожидание присутствия элемента в DOM"""
        element = self.wait.until(EC.presence_of_element_located(locator))
        logger.info(f"Элемент присутствует в DOM")
        return element
    
    @allure.step("Получение текста элемента: {locator}")
    def get_text(self, locator):
        """Получение текста элемента"""
        element = self.wait_for_element_visible(locator)
        text = element.text
        logger.info(f"Получен текст: {text[:50]}")
        return text
    
    @allure.step("Прокрутка к элементу: {locator}")
    def scroll_to_element(self, locator):
        """Прокрутка до элемента"""
        element = self.wait_for_element_present(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        logger.info(f"Прокрутка к элементу выполнена")
        return element
    
    @allure.step("Ожидание загрузки JavaScript")
    def wait_for_js_ready(self):
        """Ожидание загрузки динамического контента через JavaScript"""
        self.wait.until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )
        logger.info("Страница полностью загружена")
    
    @allure.step("Получение текущего URL")
    def get_current_url(self):
        """Получение текущего URL"""
        return self.driver.current_url
    
    @allure.step("Получение текущего окна")
    def get_current_window_handle(self):
        """Получение текущего окна"""
        return self.driver.current_window_handle
    
    @allure.step("Получение всех окон")
    def get_window_handles(self):
        """Получение списка всех открытых окон"""
        return self.driver.window_handles
    
    @allure.step("Переключение на окно: {window_handle}")
    def switch_to_window(self, window_handle):
        """Переключение на указанное окно"""
        self.driver.switch_to.window(window_handle)
        logger.info(f"Переключено на окно: {window_handle}")
    
    @allure.step("Закрытие текущего окна")
    def close_current_window(self):
        """Закрытие текущего окна"""
        self.driver.close()
        logger.info("Текущее окно закрыто")
    
    @allure.step("Ввод текста в поле: {locator}")
    def send_keys(self, locator, text):
        """Ввод текста в поле"""
        element = self.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)
        logger.info(f"Введен текст: {text[:50]}")