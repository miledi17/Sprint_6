import allure # импорировали библиотеку
from selenium.webdriver.common.by import By
from .base_page import BasePage


"""Страница подтверждения заказа"""
class OrderConfirmationPage(BasePage):
    # Локатор для сообщения об успешном создании заказа
    ORDER_CONFIRMATION_MESSAGE = (By.XPATH, "//div[contains(@class,'Order_ModalHeader')]")

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Получение сообщения об успешном создании заказа')# декоратор
    def get_order_confirmation_message(self):
        """Получает сообщение об успешном создании заказа."""
        return self.get_text(self.ORDER_CONFIRMATION_MESSAGE)

    @allure.step('Проверка появления сообщения об успешном создании заказа')# декоратор
    def is_order_confirmed(self):
        """Проверяет, появилось ли сообщение об успешном создании заказа."""
        return self.is_displayed(self.ORDER_CONFIRMATION_MESSAGE)