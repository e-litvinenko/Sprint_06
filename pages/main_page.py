import allure
from selenium.webdriver.common.by import By
from .base_page import BasePage


class MainPage(BasePage):
    
    # Локаторы
    ORDER_BUTTON_TOP = (By.XPATH, "//button[text()='Заказать']")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "(//button[text()='Заказать'])[2]")
    SCOOTER_LOGO = (By.XPATH, "//a[@class='Header_LogoScooter__3lsAR']")
    YANDEX_LOGO = (By.XPATH, "//a[@class='Header_LogoYandex__3TSOI']")
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")
    FAQ_SECTION = (By.CLASS_NAME, "accordion")

    @allure.step("Клик по верхней кнопке заказа")
    def click_top_order_button(self):
        self.click_element(self.ORDER_BUTTON_TOP)

    @allure.step("Клик по нижней кнопке заказа")
    def click_bottom_order_button(self):
        # Прокручиваем к нижней части перед кликом
        self.scroll_to_bottom()
        self.click_element(self.ORDER_BUTTON_BOTTOM)

    @allure.step("Клик на логотип Самоката")
    def click_scooter_logo(self):
        self.click_element(self.SCOOTER_LOGO)

    @allure.step("Клик на логотип Яндекса")
    def click_yandex_logo(self):
        self.click_element(self.YANDEX_LOGO)

    @allure.step("Принятие куки")
    def accept_cookies(self):
        try:
            self.click_element(self.COOKIE_BUTTON)
        except Exception:
            # Куки могут отсутствовать - это нормально
            pass

    @allure.step("Прокрутка к разделу FAQ")
    def scroll_to_faq(self):
        # Прокручиваем к элементу FAQ или вниз страницы
        self.execute_script("window.scrollTo(0, 800);")

    @allure.step("Прокрутка к нижней части страницы")
    def scroll_to_bottom(self):
        self.execute_script("window.scrollTo(0, document.body.scrollHeight);")