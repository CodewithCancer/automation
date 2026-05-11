from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SignupPage:
    def __init__(self, driver):
        # main browser driver for app
        self.driver = driver

        # long wait for slow loading elements
        self.wait = WebDriverWait(driver, 45)

        # short wait for quick elements
        self.short_wait = WebDriverWait(driver, 5)

    def signup(self, mail):
        # click SignUp button
        searchE = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='SignUp']"))
        )
        searchE.click()

        # enter name
        searchE1 = self.wait.until(
            EC.element_to_be_clickable((By.ID, "name"))
        )
        searchE1.send_keys("Automation")

        # enter email
        searchE2 = self.wait.until(
            EC.element_to_be_clickable((By.NAME, "email"))
        )
        searchE2.send_keys(mail + "@mailinator.com")

        # enter password
        searchE3 = self.wait.until(
            EC.element_to_be_clickable((By.NAME, "password"))
        )
        searchE3.send_keys("123456789")

        # enter confirm password
        searchE4 = self.wait.until(
            EC.element_to_be_clickable((By.NAME, "password_confirmation"))
        )
        searchE4.send_keys("123456789")

        # click submit button
        searchE5 = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
        )
        searchE5.click()

    def otpEnter(self, otp):
        # wait for all OTP input boxes
        otpFields = self.short_wait.until(
            EC.visibility_of_all_elements_located((By.CSS_SELECTOR, "input.otp-input"))
        )

        # enter OTP in first field
        otpFields[0].send_keys(otp)

        # click Create Account
        
        self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(.,'Create Account')] | //button[.//span[contains(normalize-space(),'Create Account')]]")
            )).click()