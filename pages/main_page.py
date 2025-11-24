import allure # импорировали библиотеку
from selenium.webdriver.support.wait import WebDriverWait
from .base_page import BasePage
from locators.main_page_locator import MainPageLocators as MPL

"""Главная страница"""
class MainPage(BasePage):
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Клик на вопрос FAQ index')# декоратор
    def click_faq_question(self, index):
        """Кликает на вопрос в FAQ."""
        self.click(MPL.FAQ_QUESTION_LOCATORS[index])

    @allure.step('Получение текста ответа на вопрос FAQ index')# декоратор
    def get_faq_answer_text(self, index):
        """Получает текст ответа на вопрос в FAQ."""
        return self.get_text(MPL.FAQ_ANSWER_LOCATORS[index])

    @allure.step('Клик на логотип Самоката.')# декоратор
    def click_samokat_logo(self):
        """Кликает на логотип Самоката."""
        self.click(MPL.SAMOKAT_LOGO)

    @allure.step('Клик на логотип Яндекса.')# декоратор
    def click_yandex_logo(self):
        """Кликает на логотип Яндекса."""
        self.click(MPL.YANDEX_LOGO)

    @allure.step('Прокрутка до конца страницы.')
    def scroll_to_end_page(self):
        """Прокручивает до конца страницы."""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    
    @allure.step('Получение текущего адреса страницы.')
    def get_current_url(self):
        return self.driver.current_url
    
    @allure.step('Ожидание драйвера.')
    def wait_driver_until(self, action):
        WebDriverWait(self.driver, 10).until(action)

    @allure.step('Переключение окна по индексу.')
    def switch_to_window_by_index(self, index):
        self.driver.switch_to.window(self.driver.window_handles[index])