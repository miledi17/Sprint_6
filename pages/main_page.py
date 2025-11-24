import allure # импорировали библиотеку
from selenium.webdriver.common.by import By
from .base_page import BasePage


"""Главная страница"""
class MainPage(BasePage):
    # Локаторы для вопросов и ответов
    FAQ_QUESTION_LOCATORS = [
        (By.ID, "accordion__heading-0"),
        (By.ID, "accordion__heading-1"),
        (By.ID, "accordion__heading-2"),
        (By.ID, "accordion__heading-3"),
        (By.ID, "accordion__heading-4"),
        (By.ID, "accordion__heading-5"),
        (By.ID, "accordion__heading-6"),
        (By.ID, "accordion__heading-7")
    ]

    FAQ_ANSWER_LOCATORS = [
        (By.ID, "accordion__panel-0"),
        (By.ID, "accordion__panel-1"),
        (By.ID, "accordion__panel-2"),
        (By.ID, "accordion__panel-3"),
        (By.ID, "accordion__panel-4"),
        (By.ID, "accordion__panel-5"),
        (By.ID, "accordion__panel-6"),
        (By.ID, "accordion__panel-7")
    ]

    # Локаторы для кнопок "Заказать"
    ORDER_BUTTON_TOP = (By.XPATH, "//div[contains(@class,'Header_Nav')]/button[contains(@class, 'Button_Button')]")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//div[contains(@class,'Home_FinishButton')]/button[contains(@class, 'Button_Button')]")

    # Локаторы для логотипов
    SAMOKAT_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]")
    YANDEX_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex')]")

    # Локатор для закрытия всплывашки(Куки)
    BUTTON_COOKIES = (By.ID, "rcc-confirm-button")


    def __init__(self, driver):
        self.driver = driver

    @allure.step('Клик на вопрос FAQ index')# декоратор
    def click_faq_question(self, index):
        """Кликает на вопрос в FAQ."""
        self.click(self.FAQ_QUESTION_LOCATORS[index])

    @allure.step('Получение текста ответа на вопрос FAQ index')# декоратор
    def get_faq_answer_text(self, index):
        """Получает текст ответа на вопрос в FAQ."""
        return self.get_text(self.FAQ_ANSWER_LOCATORS[index])

    @allure.step('Клик на кнопку "Заказать"')# декоратор
    def click_order_button(self, button_type="top"):
        """Кликает на кнопку "Заказать"."""
        if button_type == "top":
            self.click(self.ORDER_BUTTON_TOP)
        else:
            self.click(self.BUTTON_COOKIES)
            self.click(self.ORDER_BUTTON_BOTTOM)

    @allure.step('Клик на логотип Самоката.')# декоратор
    def click_samokat_logo(self):
        """Кликает на логотип Самоката."""
        self.click(self.SAMOKAT_LOGO)

    @allure.step('Клик на логотип Яндекса.')# декоратор
    def click_yandex_logo(self):
        """Кликает на логотип Яндекса."""
        self.click(self.YANDEX_LOGO)