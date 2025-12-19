from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException
from webdriver_manager.chrome import ChromeDriverManager
import sys
import time

# Initialize the driver variable to ensure it exists for the finally block
driver = None

try:
    print("Initializing Chrome Driver...")
    # Setup Chrome Driver using WebDriver Manager
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    # 1. Navigate to the demo website
    url = "https://www.saucedemo.com/"
    print(f"Navigating to {url}...")
    driver.get(url)

    # Define explicit wait
    wait = WebDriverWait(driver, 10)

    # 2. Locate Username field and enter 'standard_user'
    # Strategy: ID is the most reliable and unique selector.
    print("Locating username field...")
    username_field = wait.until(EC.presence_of_element_located((By.ID, "user-name")))
    username_field.clear()
    username_field.send_keys("standard_user")

    # 3. Locate Password field and enter 'secret_sauce'
    # Strategy: ID is used for stability.
    print("Locating password field...")
    password_field = wait.until(EC.presence_of_element_located((By.ID, "password")))
    password_field.clear()
    password_field.send_keys("secret_sauce")

    # 4. Click the Login button
    # Strategy: ID is preferred.
    print("Clicking login button...")
    login_button = wait.until(EC.element_to_be_clickable((By.ID, "login-button")))
    login_button.click()

    # 5. Wait for URL to contain 'inventory.html'
    print("Waiting for login to complete...")
    wait.until(EC.url_contains("/inventory.html"))

    print("SUCCESS")
    
    # Optional: Brief pause to let user see the result
    print("Pausing for 5 seconds to allow observation...")
    time.sleep(5)

except (TimeoutException, NoSuchElementException, WebDriverException) as e:
    print(f"Error occurred: {str(e)}")
    
    # Feature: Take screenshot on error
    if driver:
        screenshot_filename = "error_evidence.png"
        driver.save_screenshot(screenshot_filename)
        print(f"Screenshot saved as {screenshot_filename}")
    
    # Re-raise or exit with error code if needed, but requirements just say "print error"
    # We will exit with status 1 to indicate failure to the caller
    sys.exit(1)

finally:
    # Cleanup: Ensure driver.quit() always runs
    if driver:
        print("Closing the browser...")
        driver.quit()
