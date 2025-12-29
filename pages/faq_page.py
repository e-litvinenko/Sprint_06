import allure
from selenium.webdriver.common.by import By
from .base_page import BasePage

class FaqPage(BasePage):
    
    FAQ_QUESTION = (By.XPATH, ".//div[@class='accordion__button']")
    FAQ_ANSWER = (By.XPATH, ".//div[@class='accordion__panel']/p")
    
    @allure.step("Получение количества вопросов FAQ")
    def get_faq_count(self):
        return len(self.find_elements(self.FAQ_QUESTION))

    @allure.step("Клик по вопросу по индексу")
    def click_question_by_index(self, index):
        question_locator = (By.XPATH, f"(.//div[@class='accordion__button'])[{index + 1}]")
        self.click_element(question_locator)

    @allure.step("Получение текста ответа по индексу")
    def get_answer_text_by_index(self, index):
        answer_locator = (By.XPATH, f"(.//div[@class='accordion__panel']/p)[{index + 1}]")
        answer = self.wait_for_element_visible(answer_locator, timeout=10)
        return answer.text

    @allure.step("Проверка, что ответ отображается")
    def is_answer_displayed_by_index(self, index):
        answer_locator = (By.XPATH, f"(.//div[@class='accordion__panel']/p)[{index + 1}]")
        answer = self.wait_for_element_visible(answer_locator, timeout=10)
        return answer.is_displayed()