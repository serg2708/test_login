import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    drv = webdriver.Chrome(options=options)
    drv.get(URL)
    yield drv
    drv.quit()

def test_login_valid(driver):
    """TC-LOGIN-001: logowanie poprawnymi danymi"""
    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.NAME, "username")))
    driver.find_element(By.NAME, "username").send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    wait.until(EC.url_contains("dashboard"))
    assert "dashboard" in driver.current_url.lower()

def test_login_invalid(driver):
    """TC-LOGIN-002: logowanie blednym haslem"""
    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.NAME, "username")))
    driver.find_element(By.NAME, "username").send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("wrongpassword")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    error = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//*[contains(@class,'oxd-alert-content') or contains(@class,'oxd-text--p') and contains(text(),'Invalid')]")
    ))
    assert error.is_displayed()
    assert "dashboard" not in driver.current_url.lower()

def test_login_empty(driver):
    """TC-LOGIN-003: logowanie z pustymi polami username i password"""
    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.NAME, "username")))
    # Zostawiamy oba pola puste i klikamy Login
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    # Oczekujemy komunikatow walidacyjnych pod polami
    messages = wait.until(EC.presence_of_all_elements_located(
        (By.XPATH, "//*[contains(@class,'oxd-input-field-error-message')]")
    ))
    assert len(messages) >= 1, "Brak komunikatu walidacyjnego dla pustych pol"
    assert any(msg.is_displayed() for msg in messages)