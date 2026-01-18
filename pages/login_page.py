# Login Page

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.config import Config


class LoginPage(BasePage):
    
    # locators for elements on the page
    OTP_TOGGLE_BUTTON = (By.XPATH, "//div[contains(@class, 'toggler')]//div[contains(@class, 'button')][contains(normalize-space(), 'OTP')]")
    EMAIL_INPUT = (By.ID, "username")
    SIGN_IN_BUTTON = (By.XPATH, "//button[contains(@class, 'submit')][contains(normalize-space(), 'Sign In')]")
    
    # otp input boxes
    OTP_INPUT_1 = (By.CSS_SELECTOR, "input[formcontrolname='otpDigitOne']")
    OTP_INPUT_2 = (By.CSS_SELECTOR, "input[formcontrolname='otpDigitTwo']")
    OTP_INPUT_3 = (By.CSS_SELECTOR, "input[formcontrolname='otpDigitThree']")
    OTP_INPUT_4 = (By.CSS_SELECTOR, "input[formcontrolname='otpDigitFour']")
    OTP_INPUT_5 = (By.CSS_SELECTOR, "input[formcontrolname='otpDigitFive']")
    OTP_INPUT_6 = (By.CSS_SELECTOR, "input[formcontrolname='otpDigitSix']")
    
    VERIFY_BUTTON = (By.XPATH, "//button[@type='submit'][contains(@class, 'submit')][contains(normalize-space(), 'Verify')]")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.url = Config.BASE_URL
    
    def open_login_page(self):
        self.open_url(self.url)
        print("Opened login page")
    
    def click_otp_option(self):
        self.click(self.OTP_TOGGLE_BUTTON)
        print("Clicked OTP button")
    
    def enter_email(self, email):
        self.enter_text(self.EMAIL_INPUT, email)
        print("Entered email: " + email)
    
    def click_sign_in(self):
        self.click(self.SIGN_IN_BUTTON)
        print("Clicked Sign In")
    
    def enter_otp(self, otp):
        otp_boxes = [
            self.OTP_INPUT_1,
            self.OTP_INPUT_2,
            self.OTP_INPUT_3,
            self.OTP_INPUT_4,
            self.OTP_INPUT_5,
            self.OTP_INPUT_6
        ]
        
        for i in range(len(otp)):
            box = self.find_element(otp_boxes[i])
            box.clear()
            box.send_keys(otp[i])
        
        print("Entered OTP")
    
    def click_verify(self):
        self.click(self.VERIFY_BUTTON)
        print("Clicked Verify")
    
    def is_login_successful(self):
        import time
        time.sleep(3)
        current_url = self.get_current_url()
        
        if "pre-live.decoraan.com" in current_url:
            print("Login worked - on marketplace now")
            return True
        
        if "auth.decoraan.com/sign-in" not in current_url:
            print("Login worked - redirected to: " + current_url)
            return True
        
        print("Still on login page")
        return False
