import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = "https://qa-scooter.praktikum-services.ru/"

    def _wait_for_element(self, locator, time=10, find_multiple=False, visible=False):
        if find_multiple:
            if visible:
                return WebDriverWait(self.driver, time).until(
                    EC.visibility_of_all_elements_located(locator)
                )
            else:
                return WebDriverWait(self.driver, time).until(
                    EC.presence_of_all_elements_located(locator)
                )
        else:
            if visible:
                return WebDriverWait(self.driver, time).until(
                    EC.visibility_of_element_located(locator)
                )
            else:
                return WebDriverWait(self.driver, time).until(
                    EC.presence_of_element_located(locator)
                )

    def find_element(self, locator, time=10):
        with allure.step(f"Поиск элемента: {locator}"):
            return self._wait_for_element(locator, time, find_multiple=False)

    def find_elements(self, locator, time=10):
        with allure.step(f"Поиск элементов: {locator}"):
            return self._wait_for_element(locator, time, find_multiple=True)

    def wait_for_element_visible(self, locator, timeout=10):
        with allure.step(f"Ожидание видимости элемента: {locator}"):
            return self._wait_for_element(locator, timeout, find_multiple=False, visible=True)

    def go_to_site(self):
        with allure.step(f"Переход на {self.base_url}"):
            self.driver.get(self.base_url)

    def click_element(self, locator):
        with allure.step(f"Клик по элементу: {locator}"):
            self.find_element(locator).click()

    def input_text(self, locator, text):
        with allure.step(f"Ввод текста в {locator}: {text}"):
            element = self.find_element(locator)
            element.clear()
            element.send_keys(text)

    def get_current_url(self):
        with allure.step("Получение текущего URL"):
            return self.driver.current_url
    
    def execute_script(self, script, *args):
        with allure.step(f"Выполнение JavaScript: {script[:50]}..."):
            return self.driver.execute_script(script, *args)
    
    # Метод для faq_page.py (ожидание кликабельности элемента)
    def wait_for_element_clickable(self, element, timeout=10):
        with allure.step("Ожидание кликабельности элемента"):
            return WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(element)
            )
    
    # Методы для test_order.py (работа с окнами)
    def get_current_window_handle(self):
        return self.driver.current_window_handle
    
    def get_window_handles(self):
        return self.driver.window_handles
    
    def switch_to_window(self, window_handle):
        self.driver.switch_to.window(window_handle)
    
    def close_current_window(self):
        self.driver.close()

    # Метод для ожидания определенного количества окон
    def wait_for_number_of_windows(self, number, timeout=10):
        with allure.step(f"Ожидание {number} окон"):
            return WebDriverWait(self.driver, timeout).until(
                EC.number_of_windows_to_be(number)
            )

    # Метод для ожидания загрузки URL (не 'about:blank')
    def wait_for_url_not_blank(self, timeout=10):
        with allure.step("Ожидание загрузки URL"):
            return WebDriverWait(self.driver, timeout).until(
                lambda d: d.current_url != "about:blank"
            )