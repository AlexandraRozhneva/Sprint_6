import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data.test_data import TestData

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
        main_page = MainPage(driver, wait)
        main_page.open()
        main_page.close_cookie_banner()
        
        # Нажатие кнопки заказа
        if button_location == "top":
            main_page.click_order_button_top()
        else:
            main_page.click_order_button_bottom()
        
        # Заполнение формы заказа
        order_page = OrderPage(driver, wait)
        
        # Шаг 1 - данные клиента
        order_page.fill_customer_data(
            order_data["name"],
            order_data["last_name"],
            order_data["address"],
            order_data["metro"],
            order_data["phone"]
        )
        order_page.click_next_button()
        
        # Шаг 2 - данные доставки
        order_page.wait_for_second_form()
        order_page.fill_delivery_data(
            order_data["date"],
            order_data["rental_days"],
            order_data["color"],
            order_data.get("comment", "")
        )
        order_page.click_order_button()
        
        # Подтверждение заказа
        order_page.confirm_order()
        
        # Проверка успешного создания
        success_message = order_page.get_order_success_message()
        assert "Заказ оформлен" in success_message or "успешно" in success_message.lower(), \
            f"Сообщение об успехе не найдено. Получено: {success_message}"