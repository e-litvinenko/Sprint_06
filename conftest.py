import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    """Единая фикстура для создания, настройки и закрытия драйвера"""
    options = webdriver.FirefoxOptions()
    options.add_argument("--window-size=1920,1080")
    
    driver = webdriver.Firefox(options=options)
    driver.get("https://qa-scooter.praktikum-services.ru/")
    driver.maximize_window()
    
    yield driver
    driver.quit()