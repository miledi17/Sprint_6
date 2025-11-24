from selenium.webdriver.common.by import By

class OrderConfirmPageLocators:
    # Локатор для сообщения об успешном создании заказа
    ORDER_CONFIRMATION_MESSAGE = (By.XPATH, "//div[contains(@class,'Order_ModalHeader')]")