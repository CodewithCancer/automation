from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    def __init__(self, driver):
        # main browser driver for app
        self.driver = driver

        # long wait for slow loading elements
        self.wait = WebDriverWait(driver, 45)

        # short wait for quick elements
        self.short_wait = WebDriverWait(driver, 5)

    def login(self, mail):
        # enter email
        searchE = self.wait.until(
            EC.element_to_be_clickable((By.NAME, "email")))
        searchE.send_keys(mail + "@mailinator.com")

        # enter password
        searchE1 = self.short_wait.until(
            EC.element_to_be_clickable((By.NAME, "password"))
        )
        searchE1.send_keys("123456789")

        # click login button
        searchE2 = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
        )
        searchE2.click()

    def otpEnter(self, otp):
        # wait for OTP fields
        otpFields = self.wait.until(
            EC.visibility_of_all_elements_located((By.CSS_SELECTOR, "input.otp-input"))
        )

        # type OTP in first field
        otpFields[0].send_keys(otp)

        # wait for Verify Code button
        verifyBtn = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//button[contains(.,'Verify Code')] | //button[.//span[contains(normalize-space(),'Verify Code')]]")
            )
        )

        # scroll button into view
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", verifyBtn)

        # wait until button becomes clickable
        self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(.,'Verify Code')] | //button[.//span[contains(normalize-space(),'Verify Code')]]")
            )
        )

        # click with JavaScript to avoid overlay/intercept issues
        self.driver.execute_script("arguments[0].click();", verifyBtn)