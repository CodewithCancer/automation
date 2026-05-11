import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SignaturePage:
    def __init__(self, driver):
        # main browser driver
        self.driver = driver
        self.wait = WebDriverWait(driver, 45)

    def step6_signature(self):
        # open agreement
        btn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Open Agreement']"))
        )
        btn.click()

        # click agreement checkbox
        checkBox = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//div[contains(@class,'agreement-checkbox-indicator')]"))
        )
        checkBox.click()

        # locate signature canvas
        canvasElement = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "(//canvas)[1]"))
        )

        # draw signature on canvas
        actions = ActionChains(self.driver)
        actions.move_to_element_with_offset(canvasElement, 10, 10) \
            .click_and_hold() \
            .move_by_offset(50, 10) \
            .move_by_offset(20, 30) \
            .move_by_offset(-30, 20) \
            .move_by_offset(40, -10) \
            .release() \
            .perform()

        time.sleep(1.5)

        # click next button
        next_btn = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//button[contains(@class,'agreement-primary-button') and .//span[normalize-space()='Next']]")
            )
        )

        ActionChains(self.driver).move_to_element(next_btn).pause(0.5).click().perform()
