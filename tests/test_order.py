import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators.main_page_locators import MainPageLocators
from data.test_data import TestData
import logging

logger = logging.getLogger(__name__)

class TestOrder:
    """Тесты для оформления заказа"""
    
    @pytest.mark.parametrize("order_data, button_location", [
        (TestData.ORDER_DATA[0], "top"),
        (TestData.ORDER_DATA[1], "bottom"),
    ])
    def test_order_flow(self, driver, wait, order_data, button_location):
        """
        Проверка позитивного сценария заказа самоката
        """
        logger.info(f"=== ЗАПУСК ТЕСТА ЗАКАЗА ===")
        logger.info(f"Данные: {order_data['name']} {order_data['last_name']}")
        logger.info(f"Кнопка: {button_location}")
        
        # Открываем главную страницу
        main_page = MainPage(driver, wait)
        main_page.open()
        main_page.close_cookie_banner()
        
        # Нажимаем кнопку заказа
        if button_location == "top":
            main_page.click_order_button_top()
        else:
            main_page.scroll_to_element(MainPageLocators.ORDER_BUTTON_BOTTOM)
            main_page.click_order_button_bottom()
        
        logger.info("Перешли на страницу заказа")
        
        # Заполняем форму заказа
        order_page = OrderPage(driver, wait)
        
        # Шаг 1 - заполняем данные клиента
        order_page.fill_customer_data(
            order_data["name"],
            order_data["last_name"],
            order_data["address"],
            order_data["metro"],
            order_data["phone"]
        )
        
        # Нажимаем "Далее"
        order_page.click_next_button()
        
        # Шаг 2 - заполняем данные доставки
        order_page.fill_delivery_data(
            order_data["date"],
            order_data["rental_days"],
            order_data["color"],
            order_data.get("comment", "")
        )
        
        # Завершаем заказ
        order_page.click_order_button()
        order_page.confirm_order()
        
        # Проверяем успешность
        success_message = order_page.get_order_success_message()
        logger.info(f"Сообщение об успехе: {success_message}")
        
        assert "Заказ оформлен" in success_message, \
            f"Сообщение об успехе не найдено. Получено: {success_message}"
        
        logger.info("=== ТЕСТ УСПЕШНО ЗАВЕРШЕН ===")