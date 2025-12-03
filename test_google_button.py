from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time

def test_google_search_button():
    # Initialize Chrome browser
    driver = webdriver.Chrome()
    driver.get("https://www.google.com")
    driver.maximize_window()

    try:
        # Locate the Google Search button
        search_button = driver.find_element(By.NAME, "btnK")
        if search_button:
            print("✅ Button exists in the DOM")
        else:
            print("❌ Button not found")
    except NoSuchElementException:
        print("❌ Button not found (NoSuchElementException)")
    finally:
        # Optional: keep browser open briefly to see result
        time.sleep(5)
        driver.quit()
