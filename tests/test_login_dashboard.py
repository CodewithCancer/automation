import os
import sys

# allow imports from project root
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import pytest

from data.test_data import test_data

from pages.login_page import LoginPage
from pages.mailinator_page import MailinatorPage
from pages.business_info_page import BusinessInfoPage
from pages.wordpress_page import WordpressPage
from pages.keyword_page import KeywordPage
from pages.payment_page import PaymentPage
from pages.signature_page import SignaturePage
from pages.question_page import QuestionPage


def test_login_dashboard():
    # create first browser for app
    # web = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    web = webdriver.Chrome()

    # create second browser for mailinator / wordpress
    # web1 = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    web1 = webdriver.Chrome()

    try:
        # open websites
        web.get("https://app.myaio.com")
        web1.get("https://www.mailinator.com/")

        # test email username
        mail = "Automation24"

        # create page objects
        loginPage = LoginPage(web)
        mailinatorPage = MailinatorPage(web1)
        businessInfoPage = BusinessInfoPage(web)
        wordpressPage = WordpressPage(web, web1)
        keywordPage = KeywordPage(web)
        paymentPage = PaymentPage(web)
        signaturePage = SignaturePage(web)
        questionPage = QuestionPage(web)

        # perform login
        loginPage.login(mail)

        # get OTP from Mailinator
        otp = mailinatorPage.getOtp(mail)

        # enter OTP in app
        loginPage.otpEnter(otp)

        # continue remaining flow as discussed earlier
        # businessInfoPage.step1()
        # wordpressPage.step2()
        # keywordPage.step3()
        # keywordPage.step4()
        # keywordPage.step5()
        # paymentPage.step6()
        # signaturePage.step6_signature()
        # questionPage.step7()

        print("Login test completed successfully")

    except Exception as e:
        print("Login test failed:", e)
        raise

    finally:
        # always close browsers at end
        web.quit()
        web1.quit()