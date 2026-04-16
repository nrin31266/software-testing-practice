import time
from selenium.webdriver.common.by import By

def test_login_success(driver):
    """Trường hợp 1: username và password đúng"""
    # 1. Vào trang login
    driver.get("https://the-internet.herokuapp.com/login")
    
    # 2. Nhập username đúng
    username_field = driver.find_element(By.ID, "username")
    username_field.send_keys("tomsmith")
    
    # 3. Nhập password đúng
    password_field = driver.find_element(By.ID, "password")
    password_field.send_keys("SuperSecretPassword!")
    
    # 4. Click nút Login
    login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    login_button.click()
    
    # Chờ 1 chút để trang load
    time.sleep(1)
    
    # 5. Assert kiểm tra đăng nhập thành công
    # Cách 1: Kiểm tra xuất hiện thông báo thành công
    success_message = driver.find_element(By.CLASS_NAME, "success")
    assert "You logged into a secure area" in success_message.text
    
    # Cách 2: Kiểm tra URL chuyển sang trang secure
    assert "secure" in driver.current_url
    
    # Cách 3: Kiểm tra có nút Logout không
    logout_button = driver.find_element(By.CSS_SELECTOR, "a[href='/logout']")
    assert logout_button.is_displayed()


def test_login_wrong_password(driver):
    """Trường hợp 2: username đúng, password sai"""
    driver.get("https://the-internet.herokuapp.com/login")
    
    # Nhập username đúng
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    
    # Nhập password SAI
    driver.find_element(By.ID, "password").send_keys("wrongpassword")
    
    # Click Login
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    time.sleep(1)
    
    # Assert: Kiểm tra thông báo lỗi xuất hiện
    error_message = driver.find_element(By.CLASS_NAME, "error")
    assert "Your password is invalid" in error_message.text
    
    # Assert: Kiểm tra vẫn ở trang login (URL không đổi)
    assert "login" in driver.current_url


def test_login_wrong_username(driver):
    """Trường hợp 3: username sai, password đúng"""
    driver.get("https://the-internet.herokuapp.com/login")
    
    # Nhập username SAI
    driver.find_element(By.ID, "username").send_keys("wronguser")
    
    # Nhập password đúng
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    
    # Click Login
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    time.sleep(1)
    
    # Assert: Kiểm tra thông báo lỗi
    error_message = driver.find_element(By.CLASS_NAME, "error")
    assert "Your username is invalid" in error_message.text
    
    # Assert: Kiểm tra vẫn ở trang login
    assert "login" in driver.current_url