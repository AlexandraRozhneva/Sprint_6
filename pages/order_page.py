from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.common.keys import Keys
import logging

logger = logging.getLogger(__name__)

class OrderPage(BasePage):
    """Страница заказа самоката"""
    
    def fill_customer_data(self, name, last_name, address, metro_station, phone):
        """Заполнение данных клиента (шаг 1)"""
        logger.info(f"Заполнение данных клиента: {name} {last_name}")
        
        self.wait_for_element_visible(OrderPageLocators.NAME_INPUT)
        self.click_element(OrderPageLocators.NAME_INPUT)
        self.driver.find_element(*OrderPageLocators.NAME_INPUT).send_keys(name)
        
        self.click_element(OrderPageLocators.LAST_NAME_INPUT)
        self.driver.find_element(*OrderPageLocators.LAST_NAME_INPUT).send_keys(last_name)
        
        self.click_element(OrderPageLocators.ADDRESS_INPUT)
        self.driver.find_element(*OrderPageLocators.ADDRESS_INPUT).send_keys(address)
        
        # Выбор станции метро
        self.click_element(OrderPageLocators.METRO_INPUT)
        self.driver.find_element(*OrderPageLocators.METRO_INPUT).send_keys(metro_station)
        self.wait_for_element_visible(OrderPageLocators.METRO_STATION)
        self.click_element(OrderPageLocators.METRO_STATION)
        
        self.click_element(OrderPageLocators.PHONE_INPUT)
        self.driver.find_element(*OrderPageLocators.PHONE_INPUT).send_keys(phone)
        
        logger.info("Данные клиента заполнены")
    
    def click_next_button(self):
        """Нажатие кнопки Далее"""
        self.click_element(OrderPageLocators.NEXT_BUTTON)
        self.wait_for_js_ready()
        logger.info("Нажата кнопка Далее")
    
    def fill_delivery_data(self, date, rental_days, color, comment=""):
        """Заполнение данных о доставке (шаг 2)"""
        logger.info(f"Заполнение данных доставки: дата {date}, срок {rental_days} дней")
        
        # Дата доставки
        self.wait_for_element_visible(OrderPageLocators.DATE_INPUT)
        self.click_element(OrderPageLocators.DATE_INPUT)
        date_input = self.driver.find_element(*OrderPageLocators.DATE_INPUT)
        date_input.clear()
        date_input.send_keys(date)
        date_input.send_keys(Keys.ENTER)
        self.wait_for_js_ready()
        
        # Срок аренды
        self.click_element(OrderPageLocators.RENTAL_PERIOD)
        rental_options = self.driver.find_elements(*OrderPageLocators.RENTAL_OPTION)
        if rental_days <= len(rental_options):
            rental_options[rental_days - 1].click()
        else:
            rental_options[-1].click()
        
        # Выбор цвета
        if color.lower() == "black":
            self.click_element(OrderPageLocators.COLOR_BLACK)
        elif color.lower() == "grey":
            self.click_element(OrderPageLocators.COLOR_GREY)
        
        # Комментарий
        if comment:
            self.click_element(OrderPageLocators.COMMENT_INPUT)
            self.driver.find_element(*OrderPageLocators.COMMENT_INPUT).send_keys(comment)
        
        logger.info("Данные доставки заполнены")
    
    def click_order_button(self):
        """Нажатие кнопки Заказать"""
        self.click_element(OrderPageLocators.ORDER_BUTTON)
        logger.info("Нажата кнопка Заказать")
    
    def confirm_order(self):
        """Подтверждение заказа"""
        self.click_element(OrderPageLocators.CONFIRM_BUTTON)
        logger.info("Заказ подтвержден")
    
    def cancel_order(self):
        """Отмена заказа"""
        self.click_element(OrderPageLocators.CANCEL_BUTTON)
        logger.info("Заказ отменен")
    
    def get_order_success_message(self):
        """Получение сообщения об успешном создании заказа"""
        self.wait_for_element_visible(OrderPageLocators.ORDER_SUCCESS_MESSAGE)
        return self.get_text(OrderPageLocators.ORDER_SUCCESS_MESSAGE)
    
    def wait_for_second_form(self):
        """Ожидание загрузки второй формы"""
        self.wait_for_js_ready()
        self.wait_for_element_visible(OrderPageLocators.DATE_INPUT)
        logger.info("Вторая форма загружена")