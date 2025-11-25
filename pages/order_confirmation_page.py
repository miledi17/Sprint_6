import allure # импорировали библиотеку
from .base_page import BasePage
from locators.order_confirm_page_locator import OrderConfirmPageLocators as OCPL


"""Страница подтверждения заказа"""
class OrderConfirmationPage(BasePage):
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Получение сообщения об успешном создании заказа')# декоратор
    def get_order_confirmation_message(self):
        """Получает сообщение об успешном создании заказа."""
        return self.get_text(OCPL.ORDER_CONFIRMATION_MESSAGE)

    @allure.step('Проверка появления сообщения об успешном создании заказа')# декоратор
    def is_order_confirmed(self):
        """Проверяет, появилось ли сообщение об успешном создании заказа."""
        return self.is_displayed(OCPL.ORDER_CONFIRMATION_MESSAGE)