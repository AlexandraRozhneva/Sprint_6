from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException
import logging
import time

logger = logging.getLogger(__name__)

class OrderPage(BasePage):
    """Страница заказа самоката"""
    
    def fill_customer_data(self, name, last_name, address, metro_station, phone):
        """Заполнение данных клиента (шаг 1)"""
        logger.info(f"Заполнение данных клиента: {name} {last_name}")
        
        # Имя
        self.wait_for_element_visible(OrderPageLocators.NAME_INPUT)
        name_input = self.driver.find_element(*OrderPageLocators.NAME_INPUT)
        name_input.clear()
        name_input.send_keys(name)
        
        # Фамилия
        last_name_input = self.driver.find_element(*OrderPageLocators.LAST_NAME_INPUT)
        last_name_input.clear()
        last_name_input.send_keys(last_name)
        
        # Адрес
        address_input = self.driver.find_element(*OrderPageLocators.ADDRESS_INPUT)
        address_input.clear()
        address_input.send_keys(address)
        
        # Станция метро
        metro_input = self.driver.find_element(*OrderPageLocators.METRO_INPUT)
        metro_input.click()
        metro_input.clear()
        metro_input.send_keys(metro_station)
        
        # Ожидаем появления списка станций
        try:
            self.wait_for_element_visible(OrderPageLocators.METRO_LIST)
        except TimeoutException:
            logger.warning("Список станций метро не появился, пробуем еще раз")
            metro_input.send_keys(metro_station)
            self.wait_for_element_visible(OrderPageLocators.METRO_LIST)
        
        # Выбираем первую станцию из списка
        self.wait_for_element_visible(OrderPageLocators.METRO_STATION)
        self.click_element(OrderPageLocators.METRO_STATION)
        
        # Телефон
        phone_input = self.driver.find_element(*OrderPageLocators.PHONE_INPUT)
        phone_input.clear()
        phone_input.send_keys(phone)
        
        logger.info("Данные клиента заполнены")
    
    def click_next_button(self):
        """Нажатие кнопки Далее"""
        self.click_element(OrderPageLocators.NEXT_BUTTON)
        logger.info("Нажата кнопка Далее")
        
        # Ждем начала загрузки второй формы
        self.wait_for_js_ready()
        
        # Дополнительное ожидание появления элемента второй формы
        try:
            self.wait.until(lambda d: d.find_element(*OrderPageLocators.DATE_INPUT))
            logger.info("Вторая форма загружена")
        except TimeoutException:
            logger.warning("Вторая форма не загрузилась, пробуем обновить ожидание")
            self.wait_for_js_ready()
            self.wait_for_element_visible(OrderPageLocators.DATE_INPUT)
    
    def fill_delivery_data(self, date, rental_days, color, comment=""):
        """Заполнение данных о доставке (шаг 2)"""
        logger.info(f"Заполнение данных доставки: дата {date}, срок {rental_days} дней")
        
        # Дата доставки
        self.wait_for_element_visible(OrderPageLocators.DATE_INPUT)
        date_input = self.driver.find_element(*OrderPageLocators.DATE_INPUT)
        date_input.click()
        date_input.clear()
        date_input.send_keys(date)
        
        # Жмем Enter для подтверждения даты
        date_input.send_keys(Keys.ENTER)
        self.wait_for_js_ready()
        
        # Срок аренды
        self.click_element(OrderPageLocators.RENTAL_PERIOD)
        rental_options = self.driver.find_elements(*OrderPageLocators.RENTAL_OPTION)
        
        # Выбираем нужный срок аренды (1-7 дней)
        if 1 <= rental_days <= 7:
            # В выпадающем списке пункты: "сутки", "двое суток", ..., "семеро суток"
            rental_options[rental_days - 1].click()
        else:
            rental_options[0].click()
        
        # Выбор цвета
        if color.lower() == "black":
            self.click_element(OrderPageLocators.COLOR_BLACK)
        elif color.lower() == "grey":
            self.click_element(OrderPageLocators.COLOR_GREY)
        
        # Комментарий
        if comment:
            comment_input = self.driver.find_element(*OrderPageLocators.COMMENT_INPUT)
            comment_input.click()
            comment_input.send_keys(comment)
        
        logger.info("Данные доставки заполнены")
    
    def click_order_button(self):
        """Нажатие кнопки Заказать"""
        self.click_element(OrderPageLocators.ORDER_BUTTON)
        logger.info("Нажата кнопка Заказать")
    
    def confirm_order(self):
        """Подтверждение заказа"""
        self.wait_for_element_visible(OrderPageLocators.CONFIRM_BUTTON)
        self.click_element(OrderPageLocators.CONFIRM_BUTTON)
        logger.info("Заказ подтвержден")
    
    def cancel_order(self):
        """Отмена заказа"""
        self.click_element(OrderPageLocators.CANCEL_BUTTON)
        logger.info("Заказ отменен")
    
    def get_order_success_message(self):
        """Получение сообщения об успешном создании заказа"""
        self.wait_for_element_visible(OrderPageLocators.ORDER_SUCCESS_MODAL)
        self.wait_for_element_visible(OrderPageLocators.ORDER_SUCCESS_MESSAGE)
        return self.get_text(OrderPageLocators.ORDER_SUCCESS_MESSAGE)
    
    def wait_for_second_form(self):
        """Ожидание загрузки второй формы"""
        self.wait_for_js_ready()
        try:
            self.wait_for_element_visible(OrderPageLocators.DATE_INPUT)
            logger.info("Вторая форма загружена")
        except TimeoutException:
            logger.error("Вторая форма не загрузилась")
            raise