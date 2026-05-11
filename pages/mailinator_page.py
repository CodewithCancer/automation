from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MailinatorPage:
    def __init__(self, driver):
        # second browser driver for Mailinator
        self.driver = driver

        # long wait
        self.wait = WebDriverWait(driver, 30)

        # short wait
        self.short_wait = WebDriverWait(driver, 5)

    def getOtp(self, mail):
        # open Mailinator
        self.driver.get("https://www.mailinator.com/")

        # search inbox
        searchE6 = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@aria-label='Enter public inbox']"))
        )
        searchE6.send_keys(mail + Keys.ENTER)

        # open first email
        searchE7 = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//td[contains(@onclick,'showTheMessage')]"))
        )
        searchE7.click()

        # switch to iframe where email body is shown
        self.short_wait.until(
            EC.frame_to_be_available_and_switch_to_it((By.ID, "html_msg_body"))
        )

        # get OTP text from h2
        otp = self.short_wait.until(
            EC.presence_of_element_located((By.XPATH, "//h2"))
        ).text.strip()

        # keep digits only
        otp = "".join(filter(str.isdigit, otp))

        print("OTP =", otp)

        # switch back to main content
        self.driver.switch_to.default_content()

        return otp
