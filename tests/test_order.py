import allure # импорировали библиотеку
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from pages.order_confirmation_page import OrderConfirmationPage


class TestOrder:

    @pytest.mark.parametrize("button_type", ["top", "bottom"])
    @pytest.mark.parametrize("first_name, last_name, address, metro_station, phone_number, delivery_date, rental_period, color, comment", [
        ("Иван", "Иванов", "Москва, ул. Ленина, 1", "Сокольники", "89991234567", "01.08.2025", "сутки", "чёрный жемчуг", "Комментарий 1"),
        ("Алексей", "Петров", "Москва, ул. Пушкина, 2", "Бульвар Рокоссовского", "89997654321", "02.08.2025", "двое суток", "серая безысходность", "Комментарий 2")
    ])

    @allure.step('Проверка создания заказа')# декоратор
    def test_order_scooter(self, driver, button_type, first_name, last_name, address, metro_station, phone_number, delivery_date, rental_period, color, comment):
        """Проверяет успешное создание заказа."""
        self.main_page = MainPage(driver)
        self.order_page = OrderPage(driver)
        self.order_confirmation_page = OrderConfirmationPage(driver)
        self.main_page.click_order_button(button_type)
        self.order_page.enter_personal_info(first_name, last_name, address, metro_station, phone_number)
        self.order_page.enter_rental_info(delivery_date, rental_period, color, comment)
        self.order_page.confirm_order()
        assert self.order_confirmation_page.is_order_confirmed(), "Сообщение об успешном создании заказа не появилось"