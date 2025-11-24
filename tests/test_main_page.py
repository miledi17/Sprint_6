import allure # импорировали библиотеку
from selenium.webdriver.support.wait import WebDriverWait
from pages.main_page import MainPage
from selenium.webdriver.support import expected_conditions as EC
from data import Data



class TestMainPage:

    @allure.step('Проверка перехода на главную страницу «Самоката» , по клику на логотип "Самоката".')# декоратор
    def test_click_samokat_logo(self, driver):
        self.main_page = MainPage(driver)
        """Проверяет, что при нажатии на логотип «Самоката», попадёшь на главную страницу «Самоката»."""
        self.main_page.click_samokat_logo()
        assert driver.current_url == Data.URL, "Не произошел переход на главную страницу"

    @allure.step('Проверка перехода на главную страницу Дзена, по клику на логотип Яндекса')# декоратор
    def test_click_yandex_logo(self, driver):
        self.main_page = MainPage(driver)
        """Проверяет, что при нажатии на логотип Яндекса, в новом окне через редирект откроется главная страница Дзена."""
        self.main_page.click_yandex_logo()
        WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))
        # Переключиться на новую вкладку
        driver.switch_to.window(driver.window_handles[1])
        # Явное ожидание загрузки страницы
        WebDriverWait(driver, 10).until(EC.url_to_be(Data.url_dzen))
        assert Data.url_dzen == driver.current_url, "Не произошел переход на страницу Дзена"