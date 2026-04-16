
from time import sleep
def test_open_google(driver):
    # Mở Google
    driver.get("https://www.google.com")
    # Kiểm tra xem title có chứa từ "Google" không
    
    
    sleep(5)  # Thêm thời gian chờ để xem kết quả trước khi đóng trình duyệt
    assert "Google" in driver.title