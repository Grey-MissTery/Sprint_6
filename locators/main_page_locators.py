from selenium.webdriver.common.by import By

class MainPageLocators:

    QUESTION_LOCATOR = By.ID, "accordion__heading-{}"
    ANSWER_LOCATOR = By.XPATH, "//div[@id='accordion__panel-{}']/p"
    QUESTION_LOCATOR_TO_SCROLL = By.ID, "accordion__heading-7"
    ORDER_BUTTON_UP = (By.XPATH, "//button[text()='Заказать']")
    ORDER_BUTTON_DOWN = (By.XPATH, "(//button[text()='Заказать'])[2]")