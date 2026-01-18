import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from config.config import Config


class TestLogin:
    
    @pytest.fixture(autouse=True)
    def setup(self):
        # setup chrome browser
        chrome_options = Options()
        if Config.HEADLESS:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--disable-popup-blocking")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
        
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.implicitly_wait(Config.IMPLICIT_WAIT)
        self.driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
        
        self.login_page = LoginPage(self.driver)
        
        yield
        
        self.driver.quit()
    
    def test_successful_login_with_valid_credentials(self):
        # test login with email and otp
        
        print("\nTesting login with valid credentials")
        
        # open login page
        self.login_page.open_login_page()
        time.sleep(2)
        
        # click otp option
        self.login_page.click_otp_option()
        time.sleep(1)
        
        # enter email
        self.login_page.enter_email(Config.TEST_EMAIL)
        time.sleep(1)
        
        # click sign in
        self.login_page.click_sign_in()
        time.sleep(3)
        
        # enter otp
        self.login_page.enter_otp(Config.TEST_OTP)
        time.sleep(1)
        
        # click verify
        self.login_page.click_verify()
        time.sleep(3)
        
        # check if login worked
        current_url = self.driver.current_url
        print("Current URL: " + current_url)
        
        assert "login" not in current_url.lower(), "Still on login page - login failed"
        
        print("Test passed!")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
