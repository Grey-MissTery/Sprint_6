import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 5
        self.wait = WebDriverWait(self.driver, self.timeout)

    @allure.step('Открыть страницу сайта')
    def go_to_url(self, url):
        self.driver.get(url)

    @allure.step('Выполнить поиск элемента с ожиданием')
    def find_element_with_wait(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)
    
    @allure.step('Выполнить клик по элементу')
    def click_to_element(self, some):
        WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(some))
        self.driver.find_element(*some).click()
    
    @allure.step('Передать значение в поле')
    def add_text_to_element(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    @allure.step('Получить текст элемента')
    def get_text_from_element(self, locator):
        return self.find_element_with_wait(locator).text
    
    @allure.step('Отформатировать локаторы одного типа')
    def format_locators(self, locator_1, num):
        method, locator = locator_1
        locator = locator.format(num)
        return method, locator

    @allure.step('Скролл к нужному локатору')
    def scroll_to_element(self, locator):
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('Переключиться на последнюю открытую вкладку')
    def switch_to_window(self):
        all_tabs = self.driver.window_handles
        self.driver.switch_to.window(all_tabs[-1])
        