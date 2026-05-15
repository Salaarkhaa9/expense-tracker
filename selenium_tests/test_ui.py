import time
import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

APP_URL = os.environ.get("APP_URL", "http://localhost:5000")

@pytest.fixture(scope="module")
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

def test_home_page_elements(driver):
    driver.get(APP_URL)
    assert "Expense Tracker" in driver.title
    header = driver.find_element(By.ID, "main-header")
    assert header.text == "My Expenses"

def test_add_new_expense(driver):
    driver.get(APP_URL)
    
    title_input = driver.find_element(By.ID, "exp-title")
    title_input.send_keys("Coffee")
    
    amount_input = driver.find_element(By.ID, "exp-amount")
    amount_input.send_keys("4.99")
    
    add_button = driver.find_element(By.ID, "add-btn")
    add_button.click()
    
    time.sleep(2)
    
    expense_list = driver.find_element(By.ID, "expense-list")
    assert "Coffee" in expense_list.text
    assert "4.99" in expense_list.text
    
    total_amount = driver.find_element(By.ID, "total-amount")
    assert "4.99" in total_amount.text
