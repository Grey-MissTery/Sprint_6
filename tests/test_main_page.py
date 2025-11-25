import allure
import pytest
from pages.main_page import MainPage
from data import URL_MAIN_PAGE, EXPECTED_TEXT

@allure.description('''
Проверка текста ответов в разделе «Вопросы о важном» на главной странице сервиса «Яндекс.Самокат»:
1. Последовательно кликаем на каждый вопрос.
2. Получаем текст ответов.
3. Сравниваем с ожидаемым результатом.
Проверяются все 8 вопросов из раздела «Вопросы о важном»
''')
class TestMainPage: 

    @pytest.mark.parametrize(
        'num',
        [0, 1, 2, 3, 4, 5, 6, 7]
    )
    @allure.title('Параметризированный тест проверки текста ответов в разделе «Вопросы о важном»')
    def test_question_and_answer(self, num, driver): 
        main_page = MainPage(driver)
        main_page.go_to_url(URL_MAIN_PAGE)  
        actual_text = main_page.check_question_and_answer(num)
        expected_text = EXPECTED_TEXT[num] 
        
        assert actual_text == expected_text, (
            f"Текст ответа не совпадает.\n"
            f"Ожидалось: '{expected_text}'\n"
            f"Фактически: '{actual_text}'"
        )