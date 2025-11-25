import allure # импорировали библиотеку
from pages.main_page import MainPage
from selenium.webdriver.support import expected_conditions as EC
from data import Data

class TestMainPage:

    @allure.step('Проверка перехода на главную страницу «Самоката» , по клику на логотип "Самоката".')# декоратор
    def test_click_samokat_logo(self, driver):
        self.main_page = MainPage(driver)
        """Проверяет, что при нажатии на логотип «Самоката», попадёшь на главную страницу «Самоката»."""
        self.main_page.click_samokat_logo()
        currentUrl = self.main_page.get_current_url()
        assert currentUrl == Data.URL, "Не произошел переход на главную страницу"

    @allure.step('Проверка перехода на главную страницу Дзена, по клику на логотип Яндекса')# декоратор
    def test_click_yandex_logo(self, driver):
        self.main_page = MainPage(driver)
        """Проверяет, что при нажатии на логотип Яндекса, в новом окне через редирект откроется главная страница Дзена."""
        self.main_page.click_yandex_logo()
        self.main_page.wait_driver_until(EC.number_of_windows_to_be(2))
        # проверяем кол-во открытых вкладок
        windowHandles = self.main_page.get_window_handles();
        assert windowHandles == 2, "Не произошло открытие вкладки Дзена"
        # Переключиться на новую вкладку
        self.main_page.switch_to_window_by_index(1)
        # Явное ожидание загрузки страницы
        self.main_page.wait_driver_until(EC.url_to_be(Data.url_dzen))
        currentUrl = self.main_page.get_current_url()
        assert currentUrl == Data.url_dzen, "Не произошел переход на страницу Дзена"