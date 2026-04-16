# 📘 Selenium + Pytest Cheatsheet 

## 🔹 Giải thích `yield` (fixture)

**Luồng chạy:**

1. pytest gọi `fixture`
2. Chạy code **trước `yield`** (mở browser)
3. Gặp `yield` → trả `driver` cho test
4. Chạy test
5. Test xong → quay lại fixture
6. Chạy code **sau `yield`** (đóng browser)

👉 **Hiểu nhanh:**
`yield = tạm dừng → chạy test → quay lại cleanup`

---

## 🔹 Các loại Locator

| Loại  | Cú pháp           | Ví dụ                                |
| ----- | ----------------- | ------------------------------------ |
| ID    | `By.ID`           | `find_element(By.ID, "username")`    |
| Name  | `By.NAME`         | `find_element(By.NAME, "email")`     |
| Class | `By.CLASS_NAME`   | `find_element(By.CLASS_NAME, "btn")` |
| CSS   | `By.CSS_SELECTOR` | `"#email"`                           |
| XPath | `By.XPATH`        | `"//input[@id='email']"`             |

---

## 🔹 CSS Selector nhanh

```python
# ID
"#username"
"input#username"

# Class
".btn"
"button.btn"

# Attribute
"[type='submit']"
"button[type='submit']"

# Kết hợp
"input.form-control#email"

# Quan hệ
"#parent > child"   # con trực tiếp
"#parent child"     # mọi cấp
```

---

## 🔹 XPath cơ bản

```python
# Nên dùng (tương đối)
"//tag[@attr='value']"

# Ví dụ
"//input[@id='username']"
"//button[@type='submit']"

# contains
"//button[contains(@class, 'btn')]"

# text
"//button[text()='Login']"
"//h1[contains(text(),'Welcome')]"

# Tránh (tuyệt đối)
"/html/body/..."
```

---

## 🔹 Thao tác cơ bản

```python
el = driver.find_element(By.ID, "id")

el.send_keys("text")
el.click()
el.clear()

el.text
el.is_displayed()
el.get_attribute("href")
```

---

## 🔹 Assert thường dùng

```python
assert "expected" in el.text
assert el.is_displayed()
assert "login" in driver.current_url
assert "Google" in driver.title
```

---

## 🔹 Template test

```python
def test_example(driver):
    driver.get("https://example.com")

    driver.find_element(By.ID, "input").send_keys("text")
    driver.find_element(By.CSS_SELECTOR, "button").click()

    result = driver.find_element(By.CLASS_NAME, "message")
    assert "expected" in result.text
```

---

## 🔹 Chạy test

```bash
pytest -v
pytest -v tests/ui/
pytest -v tests/ui/test_login.py
pytest -v tests/ui/test_login.py::test_login_success
pytest -v -s
```
