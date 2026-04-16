import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

@pytest.fixture
def driver():
    # Khởi tạo trình duyệt Chrome (tự động quản lý driver)
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    # Đóng trình duyệt sau khi test xong
    time.sleep(5);
    driver.quit()