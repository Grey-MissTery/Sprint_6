import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators

class OrderPage(BasePage):

    @allure.step('Создаём заказ')
    def create_order(self, data, colour):
        self.add_text_to_element(OrderPageLocators.NAME_INPUT_LOCATOR, data['name'])
        self.add_text_to_element(OrderPageLocators.SURNAME_INPUT_LOCATOR, data['surname'])
        self.add_text_to_element(OrderPageLocators.ADDRESS_INPUT_LOCATOR, data['address'])
        self.click_to_element(OrderPageLocators.METRO_INPUT_LOCATOR)
        self.click_to_element(OrderPageLocators.METRO_DROPDOWN_SOKOLNIKI)
        self.add_text_to_element(OrderPageLocators.PHONE_INPUT_LOCATOR, data['phone'])
        self.click_to_element(OrderPageLocators.NEXT_BUTTON)
        self.add_text_to_element(OrderPageLocators.START_RENT_INPUT_LOCATOR, data['day'])
        self.click_to_element(OrderPageLocators.RENT_DAYS_INPUT_LOCATOR)
        self.click_to_element(OrderPageLocators.TWO_DAYS_DROPDOWN)
        self.click_to_element(colour)
        self.add_text_to_element(OrderPageLocators.COMMENT_INPUT_LOCATOR, data['comment'])
        self.click_to_element(OrderPageLocators.ORDER_BUTTON)
        self.find_element_with_wait(OrderPageLocators.PRE_CONFIRM_ORDER)
        self.click_to_element(OrderPageLocators.YES_BUTTON)
        
    @allure.step('Проверяем подтверждение заказа')
    def check_order(self):
        return self.get_text_from_element(OrderPageLocators.CONFIRM_ORDER)
    