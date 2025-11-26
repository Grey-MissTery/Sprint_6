from selenium.webdriver.common.by import By

class RedirectPageLocators:
    LOGO_SCOOTER = By.XPATH, '//*[@alt="Scooter"]'
    LOGO_YANDEX = By.XPATH, '//*[@alt="Yandex"]'
    
    MAIN_ELEMENT_DZEN_BUTTON = By.XPATH, '//*[text()="Найти"]'