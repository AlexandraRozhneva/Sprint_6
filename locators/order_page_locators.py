from selenium.webdriver.common.by import By

class OrderPageLocators:
    """Локаторы для страницы заказа"""
    
    # Шаг 1: Данные клиента
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    LAST_NAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    
    # Выбор станции метро из выпадающего списка
    METRO_STATION = (By.XPATH, "//div[@class='select-search__select']//button[contains(@class, 'Order_SelectOption')]")
    METRO_LIST = (By.XPATH, "//div[@class='select-search__select']")
    
    # Шаг 2: Данные о доставке
    DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD = (By.XPATH, "//div[@class='Dropdown-control']")
    RENTAL_OPTION = (By.XPATH, "//div[contains(@class, 'Dropdown-option')]")
    
    # Цвет самоката
    COLOR_BLACK = (By.ID, "black")
    COLOR_GREY = (By.ID, "grey")
    
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    
    ORDER_BUTTON = (By.XPATH, "//div[@class='Order_Buttons__1xGrp']//button[text()='Заказать']")
    CONFIRM_BUTTON = (By.XPATH, "//button[text()='Да']")
    CANCEL_BUTTON = (By.XPATH, "//button[text()='Нет']")
    
    # Успешное создание заказа
    ORDER_SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader__3FDaJ')]")
    ORDER_SUCCESS_MODAL = (By.XPATH, "//div[contains(@class, 'Order_Modal')]")