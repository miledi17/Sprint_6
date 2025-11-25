import allure # импорировали библиотеку
from selenium.webdriver.common.by import By
from .base_page import BasePage
from locators.order_page_locator import OrderPageLocators as OPL

"""Страница оформления заказа"""
class OrderPage(BasePage):
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Клик на верхнюю кнопку "Заказать"')
    def click_top_order_button(self):
        """Кликает на верхнюю кнопку «Заказать» в шапке сайта."""
        self.click(OPL.ORDER_BUTTON_TOP)

    @allure.step('Клик на нижнюю кнопку "Заказать"')
    def click_bottom_order_button(self):
        """Кликает на нижнюю кнопку «Заказать» на главной странице."""
        self.click(OPL.BUTTON_COOKIES)
        self.click(OPL.ORDER_BUTTON_BOTTOM)

    @allure.step('Заполнение первой части формы заказа')# декоратор
    def enter_personal_info(self, first_name, last_name, address, metro_station, phone_number):
        """Заполняет первую часть формы заказа."""
        self.send_keys(OPL.FIRST_NAME_INPUT, first_name)
        self.send_keys(OPL.LAST_NAME_INPUT, last_name)
        self.send_keys(OPL.ADDRESS_INPUT, address)
        self.click(OPL.METRO_STATION_INPUT)
        metro_station_locator = (By.XPATH, f".//div[@class='select-search__select']//button[contains(., '{metro_station}')]")
        self.click(metro_station_locator)
        self.send_keys(OPL.PHONE_NUMBER_INPUT, phone_number)
        self.click(OPL.NEXT_BUTTON)

    @allure.step('Заполнение второй части формы заказа')# декоратор
    def enter_rental_info(self, delivery_date, rental_period, color, comment):
        """Заполняет вторую часть формы заказа."""
        self.send_keys(OPL.DELIVERY_DATE_INPUT, delivery_date)
        self.click(OPL.RENTAL_PERIOD_DROPDOWN)
        rental_period_locator = (By.XPATH, f"//div[text()='{rental_period}']")
        self.click(rental_period_locator)
        color_locator = (By.XPATH, f".//label[text()='{color}']")
        self.click(color_locator)
        self.send_keys(OPL.COMMENT_INPUT, comment)
        self.click(OPL.ORDER_BUTTON)

    @allure.step('Подтверждение заказа')# декоратор
    def confirm_order(self):
        """Подтверждает заказ."""
        self.click(OPL.CONFIRM_ORDER_BUTTON)