import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from data import Data


@pytest.fixture(scope="function")
def driver():
    options = Options()
    driver = webdriver.Firefox(options=options)
    driver.maximize_window()
    driver.get(Data.URL)
    yield driver
    driver.quit()