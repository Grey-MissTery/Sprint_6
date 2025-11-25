import allure
import pytest
from pages.order_page import OrderPage
from locators.main_page_locators import MainPageLocators
from locators.order_page_locators import OrderPageLocators
from data import URL_MAIN_PAGE, ORDER_DATA_1, ORDER_DATA_2, CONFIRM_TEXT

@allure.description('''
Проверка создания заказа через две кнопки "Заказать":
1. Заполнение формы заказа тестовыми данными (два набора данных).
2. Проверка успешного оформления заказа по наличию всплывающего окна с сообщением об успешном создании заказа.
Тест проверяет:
- Работоспособность формы заказа
- Корректность обработки данных пользователя
- Возможность оформления через обе кнопки заказа: вверху страницы и внизу
- Отображение всплывающего окна с сообщением об успешном создании заказа.
''')   
class TestOrderPage:

    @pytest.mark.parametrize(
        'order_button_locator, order_data, colour', 
            [
                (MainPageLocators.ORDER_BUTTON_UP, ORDER_DATA_1, OrderPageLocators.BLACK_CHECKBOX),
                (MainPageLocators.ORDER_BUTTON_DOWN, ORDER_DATA_2, OrderPageLocators.GREY_CHECKBOX)
            ]
    )

    @allure.title('Позитивный параметризированный тест создания заказа')
    def test_create_order(self, driver, order_button_locator, order_data, colour):
        order_page = OrderPage(driver)
        order_page.go_to_url(URL_MAIN_PAGE)  
        order_page.scroll_to_element(order_button_locator)
        order_page.click_to_element(order_button_locator)   
        order_page.create_order(order_data, colour)  
        assert CONFIRM_TEXT in order_page.check_order()