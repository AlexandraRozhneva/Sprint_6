import pytest
from pages.main_page import MainPage
import logging

logger = logging.getLogger(__name__)

class TestRedirects:
    """Тесты для проверки редиректов по логотипам"""
    
    def test_scooter_logo_redirect(self, driver, wait):
        """
        Проверка, что клик по логотипу Самоката ведет на главную страницу
        """
        main_page = MainPage(driver, wait)
        main_page.open()
        main_page.close_cookie_banner()
        
        # Переход на страницу заказа
        main_page.click_order_button_top()
        
        # Клик по логотипу Самоката
        main_page.click_scooter_logo()
        
        current_url = main_page.get_current_url()
        assert "qa-scooter" in current_url, \
            f"Неверный URL после клика по логотипу Самоката: {current_url}"
    
    def test_yandex_logo_redirect(self, driver, wait):
        """
        Проверка, что клик по логотипу Яндекса открывает Дзен в новом окне
        """
        main_page = MainPage(driver, wait)
        main_page.open()
        main_page.close_cookie_banner()
        
        # Получаем текущее окно
        original_window = driver.current_window_handle
        original_windows_count = len(driver.window_handles)
        logger.info(f"Исходное количество окон: {original_windows_count}")
        
        # Клик по логотипу Яндекса
        main_page.click_yandex_logo()
        
        # Ждем открытия нового окна
        wait.until(lambda d: len(d.window_handles) > original_windows_count)
        
        # Получаем все окна
        all_windows = driver.window_handles
        logger.info(f"Количество окон после клика: {len(all_windows)}")
        
        # Находим новое окно
        new_window = None
        for window in all_windows:
            if window != original_window:
                new_window = window
                break
        
        assert new_window is not None, "Новое окно не открылось"
        
        # Переключаемся на новое окно
        main_page.switch_to_window(new_window)
        
        # Ожидаем загрузки страницы в новом окне
        wait.until(lambda d: d.current_url != "about:blank")
        wait.until(lambda d: "dzen.ru" in d.current_url or "yandex" in d.current_url.lower())
        
        # Проверяем URL нового окна
        current_url = main_page.get_current_url()
        logger.info(f"URL в новом окне: {current_url}")
        
        assert "dzen.ru" in current_url or "yandex" in current_url.lower(), \
            f"Неверный URL после клика по логотипу Яндекса: {current_url}"
        
        # Закрываем новое окно и возвращаемся к основному
        driver.close()
        driver.switch_to.window(original_window)
        logger.info("Новое окно закрыто, возврат к основному окну")