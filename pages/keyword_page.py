import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class KeywordPage:
    def __init__(self, driver):
        # main browser driver
        self.driver = driver
        self.wait = WebDriverWait(driver, 45)

    def step3(self):
        # select first 5 keywords
        rows = self.wait.until(
            EC.presence_of_all_elements_located((By.XPATH, "//tr[contains(@class,'cursor-pointer')]"))
        )

        for i in range(min(5, len(rows))):
            rows[i].click()

        # next button
        nxtbutton2 = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Next']"))
        )
        nxtbutton2.click()

    def step4(self):
        # wait a little before next keyword table loads
        time.sleep(5)

        rows2 = self.wait.until(
            EC.presence_of_all_elements_located((By.XPATH, "//tr[contains(@class,'cursor-pointer')]"))
        )

        for i in range(min(5, len(rows2))):
            rows2[i].click()

        # next button
        nxtbutton2 = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Next']"))
        )
        nxtbutton2.click()

    def step5(self):
        # wait a little before next step
        time.sleep(10)

        nxtbutton2 = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Next']"))
        )
        nxtbutton2.click()
