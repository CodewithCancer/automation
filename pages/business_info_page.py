from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class BusinessInfoPage:
    def __init__(self, driver):
        # main browser driver for app
        self.driver = driver
        self.wait = WebDriverWait(driver, 45)

    def step1(self):
        # contact number
        Contact = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@type='tel']")))
        Contact.send_keys("(786) 766-7885")

        # website
        Website = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='example.com']")))
        Website.send_keys("https://caribbeanqueenspamiami.com")

        # address
        Address = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='123 Main Street']")))
        Address.send_keys("4304 NW 7th Ave Miami, FL 33127 United States")

        # country
        Country = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='United States']")))
        Country.send_keys("United States")

        # city
        City = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='New York']")))
        City.send_keys("Miami")

        # state
        State = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='NY']")))
        State.send_keys("NY")

        # zip
        Zip = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='10001']")))
        Zip.send_keys("33127")

        # services
        services = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Enter up to 3 services separated by commas']")))
        services.send_keys("Dummy1,dummy2,dummy3")

        # business names
        business = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Your business name']")))
        business.send_keys("Caribbean Queen Spa")

        DBA = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Doing business as name']")))
        DBA.send_keys("Caribbean Queen Spa")

        Legal = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Legal business name']")))
        Legal.send_keys("Caribbean Queen Spa")

        # preserved from your original logic
        businessN = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='555) 123-4567']")))
        business.send_keys("Caribbean Queen Spa")

        # EIN
        EIN = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='12-3456789']")))
        EIN.send_keys("123456789")

        # calendar open
        calender = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//*[name()='svg' and contains(@class,'h-5')]")))
        calender.click()

        # month year title
        monthYearTitle = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class,'vc-title')]//span[normalize-space()='April 2026']"))
        )
        monthYearTitle.click()

        # year header
        yearHeader = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class,'vc-nav-title') and normalize-space()='2026']"))
        )
        yearHeader.click()

        # previous arrow twice
        prevArrow = (By.XPATH, "//button[contains(@class,'vc-nav-arrow') and .//*[name()='svg' and @width='22px']]")
        self.wait.until(EC.element_to_be_clickable(prevArrow)).click()
        self.wait.until(EC.element_to_be_clickable(prevArrow)).click()

        # year 1996
        year1996 = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[@data-id='1996' and @aria-label='1996']"))
        )
        year1996.click()

        # month May
        mayBtn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[@data-id='1996.05' and @aria-label='May']"))
        )
        mayBtn.click()

        # day 15
        day15 = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//div[@role='button' and @aria-label='Wednesday, May 15, 1996' and @aria-disabled='false']"))
        )
        day15.click()

        # entity dropdown
        entityDropdown = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//select[contains(@class,'input-field')]"))
        )
        select = Select(entityDropdown)
        select.select_by_visible_text("LLC")

        # industry
        industry = "Acai Bowls"
        dropdownInput = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Select Industry']"))
        )
        dropdownInput.send_keys(industry + Keys.ENTER)

        # next button
        Nextbtn = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[span='Next']")))
        Nextbtn.click()
