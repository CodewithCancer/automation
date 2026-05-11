import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class QuestionPage:
    def __init__(self, driver):
        # main browser driver
        self.driver = driver
        self.wait = WebDriverWait(driver, 45)

    def step7(self):
        # loop through 12 questions
        for i in range(1, 13):
            self.wait.until(
                EC.visibility_of_element_located(
                    (By.XPATH, f"//span[contains(normalize-space(),'Question {i} of 12')]")
                )
            )

            # select second option
            options = self.wait.until(
                EC.visibility_of_all_elements_located(
                    (By.XPATH, "//div[contains(@class,'max-w-[510px]')]//div[contains(@class,'space-y-3')]/button")
                )
            )

            options[1].click()
            time.sleep(1)

        # click all set button
        allSetBtn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[.//span[normalize-space()='All set']]") )
        )
        allSetBtn.click()
