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
    
    def click_element(self, locator):
        """Клик по элементу с использованием JavaScript для обхода перекрытий"""
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            self.driver.execute_script("arguments[0].click();", element)
            logger.info(f"Клик по элементу {locator}")
        except TimeoutException:
            logger.error(f"Элемент {locator} не кликабелен")
            raise
    
    def wait_for_element_visible(self, locator):
        """Ожидание видимости элемента"""
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            logger.info(f"Элемент {locator} видим")
            return element
        except TimeoutException:
            logger.error(f"Элемент {locator} не появился")
            raise
    
    def wait_for_element_present(self, locator):
        """Ожидание присутствия элемента в DOM"""
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            logger.info(f"Элемент {locator} присутствует в DOM")
            return element
        except TimeoutException:
            logger.error(f"Элемент {locator} не найден в DOM")
            raise
    
    def get_text(self, locator):
        """Получение текста элемента"""
        element = self.wait_for_element_visible(locator)
        text = element.text
        logger.info(f"Получен текст: {text[:50]}")
        return text
    
    def scroll_to_element(self, locator):
        """Прокрутка до элемента"""
        element = self.wait_for_element_present(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        logger.info(f"Прокрутка к элементу {locator}")
        return element
    
    def wait_for_js_ready(self):
        """Ожидание загрузки динамического контента через JavaScript"""
        try:
            self.wait.until(
                lambda d: d.execute_script("return document.readyState") == "complete"
            )
            logger.info("Страница полностью загружена")
        except TimeoutException:
            logger.warning("Таймаут ожидания загрузки JavaScript")
    
    def wait_for_url_change(self, old_url):
        """Ожидание изменения URL"""
        try:
            self.wait.until(lambda d: d.current_url != old_url)
            logger.info(f"URL изменился: {self.driver.current_url}")
        except TimeoutException:
            logger.warning("Таймаут ожидания изменения URL")