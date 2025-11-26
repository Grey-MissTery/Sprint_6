import sys
import os
import pytest
from selenium import webdriver

current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    driver.implicitly_wait(10)
    
    driver.set_window_size(1920, 1080) # Устанавливаем размер окна для удобства
    
    yield driver
    driver.quit()