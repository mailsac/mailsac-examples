.. meta::
   :description: Test signup codes, magic links and password-reset emails in Selenium with
      Python. A short helper waits for the email over a REST API and reads its code or link.

.. _doc_guide_selenium:

Test Email with Selenium
========================

Selenium drives the browser and can't open an inbox. Let your app send its email to a new
Mailsac address, wait for it over the REST API, and use the code or link in the same test.

This guide uses Python. You need a free `Mailsac API key <https://mailsac.com/api-keys>`_ and:

.. code-block:: bash

    pip install selenium requests pytest

Write the test
--------------

Save this as ``test_signup.py``. Change the element names and the subject to match your app.

.. code-block:: python

    import os
    import re
    import time
    import uuid

    import requests
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait

    API = "https://mailsac.com/api"
    HEADERS = {"Mailsac-Key": os.environ["MAILSAC_API_KEY"]}
    APP_URL = os.environ.get("APP_URL", "http://localhost:3000")


    def new_address():
        """A new address for every test. There is nothing to create first."""
        return f"signup-{uuid.uuid4()}@{os.environ.get('MAILSAC_DOMAIN', 'mailsac.com')}"


    def wait_for_email(address, subject, timeout=60):
        """Checks the inbox every two seconds until the email arrives."""
        deadline = time.time() + timeout
        while time.time() < deadline:
            res = requests.get(f"{API}/addresses/{address}/messages", headers=HEADERS, timeout=10)
            res.raise_for_status()
            for message in res.json():
                if subject in message["subject"]:
                    body = requests.get(f"{API}/text/{address}/{message['_id']}", headers=HEADERS, timeout=10)
                    return message["links"], body.text
            time.sleep(2)
        raise TimeoutError(f'No "{subject}" email arrived for {address}')


    def test_signup_with_emailed_code():
        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        driver = webdriver.Chrome(options=options)
        try:
            address = new_address()
            driver.get(APP_URL)
            driver.find_element(By.NAME, "email").send_keys(address)
            driver.find_element(By.CSS_SELECTOR, "button[type=submit]").click()

            links, text = wait_for_email(address, "Confirm your email")
            code = re.search(r"\b\d{6}\b", text).group()

            driver.find_element(By.NAME, "code").send_keys(code)
            driver.find_element(By.CSS_SELECTOR, "button[type=submit]").click()
            WebDriverWait(driver, 10).until(lambda d: "Email verified" in d.page_source)
        finally:
            driver.quit()

To follow a link instead of typing a code, pick it from ``links`` and open it with
``driver.get``. A password-reset test works the same way.

Run it
------

.. code-block:: bash

    export MAILSAC_API_KEY=your_api_key
    export APP_URL=https://staging.example.com
    pytest test_signup.py

Every test uses its own address, so tests can run in parallel. In CI, save the key as a
secret and pass it to the test step as ``MAILSAC_API_KEY``.

Keep test email private
-----------------------

Anyone can read a public ``@mailsac.com`` inbox, so use made-up data there. For codes and
links that work on a real account, use an address at your own
:ref:`custom domain <doc_custom_domains>`. A subdomain such as ``yourteam.msdc.co`` needs no
DNS changes and is included in every paid plan. Set ``MAILSAC_DOMAIN`` to your domain and the tests use it.

If the email doesn't arrive
---------------------------

- Open https://mailsac.com/inbox/ followed by the address to see what arrived.
- Check that your app sent the email to that exact address, and that the subject matches.
- A 401 means the API key is wrong. A 429 means the account has used its operations
  for the month.
- :doc:`Missing Email </help/missing_mail>` lists the other causes.

More
----

- `Selenium with Node.js <https://blog.mailsac.com/using-selenium-to-test-account-signup/>`_
- `Selenium with Java <https://mailsac.com/pages/test-otp-and-magic-link-emails/>`_, on the page
  about one-time codes and magic links
- :ref:`doc_guide_playwright` and :ref:`doc_guide_cypress`
