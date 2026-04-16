import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

# Helper function để tái sử dụng bước đăng nhập cho các test dưới
def login_for_test(driver, wait):
    driver.get("https://www.saucedemo.com/")
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    wait.until(EC.url_contains("inventory.html"))


# ============================================
# 1. KIỂM THỬ CHỨC NĂNG ĐĂNG NHẬP
# ============================================

@pytest.mark.parametrize("username,password,expected_message,should_succeed", [
    ("standard_user", "secret_sauce", "Products", True),
    ("standard_user", "wrongpass", "Epic sadface", False),
    ("wronguser", "secret_sauce", "Epic sadface", False),
    ("wronguser", "wrongpass", "Epic sadface", False),
    ("", "secret_sauce", "Username is required", False),
    ("standard_user", "", "Password is required", False),
])
def test_login(driver, username, password, expected_message, should_succeed):
    driver.get("https://www.saucedemo.com/")
    wait = WebDriverWait(driver, 5)
    
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()
    
    if should_succeed:
        title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title"))).text
        assert "Products" in title
        assert "inventory.html" in driver.current_url
    else:
        error = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']")))
        assert expected_message in error.text


# ============================================
# 2. KIỂM THỬ THÊM SẢN PHẨM VÀO GIỎ HÀNG
# ============================================

def test_add_to_cart(driver):
    wait = WebDriverWait(driver, 5)
    login_for_test(driver, wait)
    
    # Click thêm sản phẩm và đợi badge giỏ hàng xuất hiện
    wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))).click()
    cart_count = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
    assert int(cart_count.text) == 1
    
    # Vào giỏ hàng kiểm tra
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    cart_item = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item_name")))
    assert "Sauce Labs Backpack" in cart_item.text


def test_add_multiple_products(driver):
    wait = WebDriverWait(driver, 5)
    login_for_test(driver, wait)
    
    # Thêm 2 sản phẩm
    wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))).click()
    wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-bike-light"))).click()
    
    # Kiểm tra badge hiển thị số 2
    cart_count = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
    assert int(cart_count.text) == 2


# ============================================
# 3. KIỂM THỬ XÓA SẢN PHẨM
# ============================================

def test_remove_from_cart(driver):
    wait = WebDriverWait(driver, 5)
    login_for_test(driver, wait)
    
    # Thêm sản phẩm
    wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))).click()
    wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))) # Đảm bảo đã thêm xong
    
    # Vào giỏ hàng
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    
    # Xóa sản phẩm
    wait.until(EC.element_to_be_clickable((By.ID, "remove-sauce-labs-backpack"))).click()
    
    # Kiểm tra giỏ trống (badge biến mất và list item bằng 0)
    wait.until(EC.invisibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
    cart_items = driver.find_elements(By.CLASS_NAME, "cart_item")
    assert len(cart_items) == 0


# ============================================
# 4. KIỂM THỬ SẮP XẾP
# ============================================

def test_sort_by_name_az(driver):
    wait = WebDriverWait(driver, 5)
    login_for_test(driver, wait)
    
    sort_dropdown = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "product_sort_container")))
    Select(sort_dropdown).select_by_value("az")
    
    products = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item_name")))
    names = [p.text for p in products]
    assert names == sorted(names)


def test_sort_by_price_low_high(driver):
    wait = WebDriverWait(driver, 5)
    login_for_test(driver, wait)
    
    sort_dropdown = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "product_sort_container")))
    Select(sort_dropdown).select_by_value("lohi")
    
    prices = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item_price")))
    price_values = [float(p.text.replace("$", "")) for p in prices]
    assert price_values == sorted(price_values)


# ============================================
# 5. KIỂM THỬ THANH TOÁN
# ============================================

def test_checkout_success(driver):
    wait = WebDriverWait(driver, 5)
    login_for_test(driver, wait)
    
    # Thêm sản phẩm và vào giỏ hàng
    wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))).click()
    wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    
    # Click Checkout
    wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()
    
    # Điền thông tin
    wait.until(EC.visibility_of_element_located((By.ID, "first-name"))).send_keys("Nguyen")
    driver.find_element(By.ID, "last-name").send_keys("Van A")
    driver.find_element(By.ID, "postal-code").send_keys("700000")
    driver.find_element(By.ID, "continue").click()
    
    # Kiểm tra trang Overview
    title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title"))).text
    assert "Checkout: Overview" in title
    
    # Hoàn tất
    driver.find_element(By.ID, "finish").click()
    success_message = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))).text
    assert "Thank you for your order" in success_message


def test_checkout_empty_info(driver):
    wait = WebDriverWait(driver, 5)
    login_for_test(driver, wait)
    
    # Thêm sản phẩm và vào Checkout
    wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))).click()
    wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()
    
    # Không nhập gì, click Continue
    wait.until(EC.element_to_be_clickable((By.ID, "continue"))).click()
    
    # Kiểm tra báo lỗi
    error = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']")))
    assert "First Name is required" in error.text