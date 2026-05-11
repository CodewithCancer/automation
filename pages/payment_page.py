import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class PaymentPage:
    def __init__(self, driver):
        # main browser driver
        self.driver = driver
        self.wait = WebDriverWait(driver, 45)

    def step6(self):
        # choose plan
        btnpay = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//h3[text()='Steady & Solid']/following::button[1]"))
        )
        btnpay.click()

        # billing email
        nmiemail = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@name='email']")))
        nmiemail.send_keys("automation1@mailinator.com")

        # full name
        nminame = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@name='fullName']")))
        nminame.send_keys("test tester")

        # address
        nmist = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@name='address1']")))
        nmist.send_keys("4 Amex Street, Southampton")

        # city
        nmicity = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@name='city']")))
        nmicity.send_keys("New York")

        # state dropdown
        dropdown = self.wait.until(EC.element_to_be_clickable((By.ID, "state")))
        selet = Select(dropdown)
        selet.select_by_visible_text("New York")

        # zip
        nmizip = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@name='zip']")))
        nmizip.send_keys("SO31 6XY")

        # card number frame
        self.wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "CollectJSInlineccnumber")))
        self.wait.until(EC.element_to_be_clickable((By.NAME, "ccnumber"))).send_keys("376100000000004")
        self.driver.switch_to.default_content()

        # expiry frame
        self.wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "CollectJSInlineccexp")))
        self.wait.until(EC.element_to_be_clickable((By.NAME, "ccexp"))).send_keys("0928")
        self.driver.switch_to.default_content()

        # cvv frame
        self.wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "CollectJSInlinecvv")))
        self.wait.until(EC.element_to_be_clickable((By.NAME, "cvv"))).send_keys("3761")
        self.driver.switch_to.default_content()

        # submit payment
        nmisub = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))
        nmisub.click()

        # manual wait for captcha / processing
        time.sleep(40)
