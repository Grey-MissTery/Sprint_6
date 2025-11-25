import allure
import pytest
from pages.redirect_page import RedirectPage
from data import URL_ORDER_PAGE

@allure.description('''
Проверка редиректов при клике на логотипы в сервисе заказа.
Тесты проверяют корректность переходов:
- На главную страницу «Самоката»
- На главную страницу Дзена
''')
class TestRedirect:

    @allure.title('Редирект на главную страницу сервиса «Яндекс.Самокат»')
    def test_redirect_scooter(self, driver):
        """
        Тест проверяет редирект на главную страницу сервиса «Яндекс.Самокат»
        при клике на логотип Самоката.
        
        Проверяет, что пользователь может вернуться на главную страницу
        из любого раздела сервиса через клик по логотипу.
        """
        redirect_page = RedirectPage(driver)
        redirect_page.go_to_url(URL_ORDER_PAGE)
        element = redirect_page.click_to_logo_scooter()
        assert element.is_displayed()

    @allure.title('Редирект на главную страницу Дзена') 
    def test_redirect_yandex(self, driver):
        """
        Тест проверяет редирект на главную страницу Дзена
        при клике на логотип Яндекса.
        
        Проверяет корректность открытия новой вкладки
        и переход на главную страницу Дзена.
        """
        redirect_page = RedirectPage(driver)
        redirect_page.go_to_url(URL_ORDER_PAGE)
        element = redirect_page.click_to_logo_yandex()
        assert element.is_displayed()