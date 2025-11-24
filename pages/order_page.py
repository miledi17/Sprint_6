import allure # импорировали библиотеку
from selenium.webdriver.common.by import By
from .base_page import BasePage


"""Страница оформления заказа"""
class OrderPage(BasePage):
    # Локаторы для полей формы
    FIRST_NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    LAST_NAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_STATION_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE_NUMBER_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    DELIVERY_DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD_DROPDOWN = (By.CLASS_NAME, "Dropdown-arrow")
    COLOR_CHECKBOX = (By.XPATH, "//input[@type='checkbox']")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//div[contains(@class,'Order_Buttons')]/button[contains(text(), 'Заказать')]")
    CONFIRM_ORDER_BUTTON = (By.XPATH, "//button[text()='Да']")

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Заполнение первой части формы заказа')# декоратор
    def enter_personal_info(self, first_name, last_name, address, metro_station, phone_number):
        """Заполняет первую часть формы заказа."""
        self.send_keys(self.FIRST_NAME_INPUT, first_name)
        self.send_keys(self.LAST_NAME_INPUT, last_name)
        self.send_keys(self.ADDRESS_INPUT, address)
        self.click(self.METRO_STATION_INPUT)
        metro_station_locator = (By.XPATH, f".//div[@class='select-search__select']//button[contains(., '{metro_station}')]")
        self.click(metro_station_locator)
        self.send_keys(self.PHONE_NUMBER_INPUT, phone_number)
        self.click(self.NEXT_BUTTON)

    @allure.step('Заполнение второй части формы заказа')# декоратор
    def enter_rental_info(self, delivery_date, rental_period, color, comment):
        """Заполняет вторую часть формы заказа."""
        self.send_keys(self.DELIVERY_DATE_INPUT, delivery_date)
        self.click(self.RENTAL_PERIOD_DROPDOWN)
        rental_period_locator = (By.XPATH, f"//div[text()='{rental_period}']")
        self.click(rental_period_locator)
        color_locator = (By.XPATH, f".//label[text()='{color}']")
        self.click(color_locator)
        self.send_keys(self.COMMENT_INPUT, comment)
        self.click(self.ORDER_BUTTON)

    @allure.step('Подтверждение заказа')# декоратор
    def confirm_order(self):
        """Подтверждает заказ."""
        self.click(self.CONFIRM_ORDER_BUTTON)