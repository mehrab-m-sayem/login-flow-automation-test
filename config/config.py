# Config file for test settings

class Config:
    # urls
    BASE_URL = ""   # login page URL
    HOME_URL = ""   # post-login home page URL
    
    # test credentials
    TEST_EMAIL = "" #valid email
    TEST_OTP = ""   #test OTP code
    
    # browser settings
    BROWSER = "chrome"
    HEADLESS = False
    
    # timeouts
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 20
    PAGE_LOAD_TIMEOUT = 30
