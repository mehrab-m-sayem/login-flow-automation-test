import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from config.config import Config


def run_login_test():
    
    print("\n" + "="*50)
    print("LOGIN AUTOMATION TEST")
    print("="*50)
    print("URL: " + Config.BASE_URL)
    print("Email: " + Config.TEST_EMAIL)
    print("OTP: " + Config.TEST_OTP)
    print("="*50 + "\n")
    
    # setup chrome
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--disable-popup-blocking")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
    
    if Config.HEADLESS:
        chrome_options.add_argument("--headless")
    
    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(Config.IMPLICIT_WAIT)
    driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
    
    login_page = LoginPage(driver)
    
    try:
        # step 1 - open the login page
        print("\n[Step 1] Opening login page...")
        login_page.open_login_page()
        time.sleep(2)
        
        # step 2 - click otp option
        print("\n[Step 2] Clicking OTP toggle...")
        login_page.click_otp_option()
        time.sleep(1)
        
        # step 3 - enter email
        print("\n[Step 3] Entering email...")
        login_page.enter_email(Config.TEST_EMAIL)
        time.sleep(1)
        
        # step 4 - click sign in
        print("\n[Step 4] Clicking Sign In...")
        login_page.click_sign_in()
        time.sleep(3)
        
        # step 5 - enter otp
        print("\n[Step 5] Entering OTP...")
        login_page.enter_otp(Config.TEST_OTP)
        time.sleep(1)
        
        # step 6 - click verify
        print("\n[Step 6] Clicking Verify...")
        login_page.click_verify()
        time.sleep(4)
        
        # step 7 - check if it worked
        print("\n[Step 7] Checking result...")
        current_url = driver.current_url
        print("Current URL: " + current_url)
        
        if "pre-live.decoraan.com" in current_url:
            print("SUCCESS - Redirected to Marketplace")
            test_passed = True
        elif "auth.decoraan.com/sign-in" not in current_url:
            print("SUCCESS - Redirected away from login page")
            test_passed = True
        else:
            print("FAILED - Still on login page")
            test_passed = False
        
        print("\n" + "="*50)
        print("TEST FINISHED")
        print("="*50)
        
    except Exception as e:
        print("\nERROR: " + str(e))
        
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    run_login_test()
