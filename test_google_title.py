import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture
def setup_teardown():
    service = Service(r"F:\chromedriver-win32\chromedriver2\chromedriver.exe")
    driver = webdriver.Chrome(service=service)
    yield driver
    driver.quit()

def test_google_title(setup_teardown):
    driver = setup_teardown
    driver.get("https://www.google.com")
    print("Page title:", driver.title)
    assert "Google" in driver.title, "Test Failed: title mismatch"
    print("✅ Test completed successfully!")
