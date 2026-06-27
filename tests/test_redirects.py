import pytest
from pages.main_page import MainPage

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
        
        # Получаем текущие окна
        original_window = driver.current_window_handle
        
        # Клик по логотипу Яндекса
        main_page.click_yandex_logo()
        
        # Переключаемся на новое окно
        all_windows = driver.window_handles
        # Ждем появления нового окна
        wait.until(lambda d: len(d.window_handles) > 1)
        
        # Переключаемся на последнее открытое окно
        new_window = [w for w in all_windows if w != original_window][0]
        driver.switch_to.window(new_window)
        
        # Проверяем URL нового окна
        current_url = driver.current_url
        assert "dzen.ru" in current_url or "yandex" in current_url.lower(), \
            f"Неверный URL после клика по логотипу Яндекса: {current_url}"
        
        # Закрываем новое окно и возвращаемся к основному
        driver.close()
        driver.switch_to.window(original_window)