import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture
def driver():
    service = Service(r"F:\chromedriver-win32\chromedriver2\chromedriver.exe")
    #service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    yield driver
    driver.quit()

def test_google_search(driver):
    driver.get("https://www.google.com")
    driver.maximize_window()

    search_box = driver.find_element(By.NAME, "q")
    search_box.send_keys("Selenium Python")
    search_box.send_keys(Keys.RETURN)

    WebDriverWait(driver, 10).until(EC.title_contains("Selenium"))
    print("Page Title:", driver.title)

    assert "selenium" in driver.title.lower() or "python" in driver.title.lower()
    print("✅ Google search functionality working fine!")
