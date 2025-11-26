import allure
from locators.redirect_page_locators import RedirectPageLocators
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class RedirectPage(BasePage):

    @allure.step('Проверяем редирект на главную страницу Яндекс.Самокат')
    def click_to_logo_scooter(self):
        self.click_to_element(RedirectPageLocators.LOGO_SCOOTER)
        return self.find_element_with_wait(MainPageLocators.ORDER_BUTTON_UP)

    @allure.step('Проверяем редирект на страницу Яндекс.Дзен')
    def click_to_logo_yandex(self):
        self.click_to_element(RedirectPageLocators.LOGO_YANDEX)
        self.switch_to_window()
        return self.find_element_with_wait(RedirectPageLocators.MAIN_ELEMENT_DZEN_BUTTON)
    