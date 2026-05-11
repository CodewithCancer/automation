from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class WordpressPage:
    def __init__(self, driver, driver2):
        # driver = app browser
        # driver2 = WordPress / Mailinator side browser
        self.driver = driver
        self.driver2 = driver2
        self.wait = WebDriverWait(driver, 45)
        self.wait2 = WebDriverWait(driver2, 30)

    def step2(self):
        WP_Website = "https://caribbeanqueenspamiami.com/site-in"

        # copy API key
        Apikey = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@title='Copy API Key']")))
        Apikey.click()

        # open WordPress login page
        self.driver2.get(WP_Website)

        # login WordPress
        email = self.wait2.until(EC.element_to_be_clickable((By.XPATH, "//input[@name='log']")))
        email.send_keys("caribbeanqueensp")

        password = self.wait2.until(EC.element_to_be_clickable((By.XPATH, "//input[@name='pwd']")))
        password.send_keys("hAjXH1[ksX=x")

        WP_submit = self.wait2.until(EC.element_to_be_clickable((By.XPATH, "//input[@type='submit']")))
        WP_submit.click()

        # open plugins page
        WP = self.wait2.until(EC.element_to_be_clickable((By.XPATH, "//div[@class='wp-menu-name']//span[@class='plugin-count']")))
        WP.click()

        addplug = self.wait2.until(EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Add Plugin']")))
        addplug.click()

        # search plugin
        plugsearch = self.wait2.until(EC.element_to_be_clickable((By.XPATH, "//input[@id='search-plugins']")))
        plugsearch.send_keys("MyAIO")

        # install plugin
        pluginstall = self.wait2.until(
            EC.element_to_be_clickable((By.XPATH, "//a[@data-slug='myaio-your-ai-powered-co-founder']"))
        )
        pluginstall.click()

        # activate plugin
        activplug = self.wait2.until(
            EC.element_to_be_clickable((By.XPATH, "//a[@class='button activate-now button-primary']"))
        )
        activplug.click()

        # paste API key
        apikeypaste = self.wait2.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@name='myaio_sac_api_key']"))
        )
        apikeypaste.send_keys(Keys.CONTROL, "v")

        # validate and save
        valisave = self.wait2.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@value='Validate & Save']"))
        )
        valisave.click()

        # back to app and check status
        check_status = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Check Status']"))
        )
        check_status.click()

        # next
        nxtbutton = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Next']"))
        )
        nxtbutton.click()
