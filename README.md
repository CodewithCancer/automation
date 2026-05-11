# MyAIO Python Selenium POM (Simple Version)

This is a simple Python Selenium Page Object Model project for VS Code.

## Project structure

```
myaio_python_pom_simple/
├── pages/
│   ├── signup_page.py
│   ├── login_page.py
│   ├── mailinator_page.py
│   ├── business_info_page.py
│   ├── wordpress_page.py
│   ├── keyword_page.py
│   ├── payment_page.py
│   ├── signature_page.py
│   └── question_page.py
├── tests/
│   ├── test_signup_dashboard.py
│   └── test_login_dashboard.py
├── requirements.txt
└── README.md
```

## Install

Open the folder in VS Code, then run:

```bash
pip install -r requirements.txt
```

## Run signup test

```bash
python tests/test_signup_dashboard.py
```

## Run login test

```bash
python tests/test_login_dashboard.py
```

## Notes

- This is a simple version without a separate DriverClass.
- The browser is opened directly inside the test file.
- Browsers are closed in the `finally` block.
- Your original flow and page split are kept as close as possible.
- The login flow still includes OTP/onboarding follow-up because that is how your earlier flow was structured.
