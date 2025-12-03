from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def test_google_title():
    service = Service(r"F:\chromedriver-win32\chromedriver2\chromedriver.exe")
    driver = webdriver.Chrome(service = service)
    driver.get("https://www.google.com")

    print("Page title:", driver.title)
    assert "Google" in driver.title, "Test Failed: Title mismatch"
    print("✅ Test completed successfully!")
    driver.quit()

if __name__ == "__main__":
    test_google_title()
