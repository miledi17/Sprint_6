import allure # импорировали библиотеку
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Клик по элементу locator')# декоратор
    def click(self, locator, timeout=10):
        """Кликает на элемент."""
        WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        ).click()

    @allure.step('Ввод текста в поле locator')# декоратор
    def send_keys(self, locator, text, timeout=10):
        """Вводит текст в поле."""
        WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        ).send_keys(text)

    @allure.step('Получение текста элемента locator')# декоратор
    def get_text(self, locator, timeout=10):
        """Получает текст элемента."""
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        ).text

    @allure.step('Проверка видимости элемента locator')# декоратор
    def is_displayed(self, locator, timeout=10):
        """Проверяет, отображается ли элемент."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except:
            return False
        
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

    @allure.step('Получение кол-ва вкладок браузера')
    def get_window_handles(self):
        return len(self.driver.window_handles)

    @allure.step('Переключение окна по индексу.')
    def switch_to_window_by_index(self, index):
        self.driver.switch_to.window(self.driver.window_handles[index]) 

