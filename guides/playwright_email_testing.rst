.. meta::
   :description: Test signup codes, magic links and password-reset emails in Playwright.
      A short helper that waits for the email over a REST API, and two complete tests.

.. _doc_guide_playwright:

Test Email with Playwright
==========================

Playwright can't open an inbox. Let your app send its email to a new Mailsac address, wait
for it over the REST API, and use the code or link in the same test.

You need Node.js 20 or later, a Playwright project and a free
`Mailsac API key <https://mailsac.com/api-keys>`_.

Add the helper
--------------

Save this as ``tests/mailsac.ts``. It has no dependencies.

.. code-block:: typescript

    import { randomUUID } from 'node:crypto';

    const api = 'https://mailsac.com/api';
    const headers = { 'Mailsac-Key': process.env.MAILSAC_API_KEY! };

    // A new address for every test. There is nothing to create first.
    export function newAddress() {
      return `signup-${randomUUID()}@${process.env.MAILSAC_DOMAIN || 'mailsac.com'}`;
    }

    // Checks the inbox every two seconds until the email arrives.
    export async function waitForEmail(address: string, subject: string, timeoutMs = 60_000) {
      const deadline = Date.now() + timeoutMs;
      while (Date.now() < deadline) {
        const res = await fetch(`${api}/addresses/${address}/messages`, { headers });
        if (!res.ok) throw new Error(`Mailsac API returned ${res.status}`);
        const messages: { _id: string; subject: string; links: string[] }[] = await res.json();
        const message = messages.find((m) => m.subject.includes(subject));
        if (message) {
          const body = await fetch(`${api}/text/${address}/${message._id}`, { headers });
          return { links: message.links, text: await body.text() };
        }
        await new Promise((resolve) => setTimeout(resolve, 2_000));
      }
      throw new Error(`No "${subject}" email arrived for ${address}`);
    }

Write the tests
---------------

Save this as ``tests/signup.spec.ts``. Change the labels, the button names and the subject
to match your app. A password-reset test works the same way: request the reset, wait for the
email and open its link.

.. code-block:: typescript

    import { test, expect } from '@playwright/test';
    import { newAddress, waitForEmail } from './mailsac';

    test.setTimeout(90_000); // longer than the 60-second wait for the email

    test('confirms a signup with the emailed code', async ({ page }) => {
      const address = newAddress();
      await page.goto('/');
      await page.getByLabel('Email').fill(address);
      await page.getByRole('button', { name: 'Sign up' }).click();

      const email = await waitForEmail(address, 'Confirm your email');
      const code = email.text.match(/\b\d{6}\b/)![0];

      await page.getByLabel('6-digit code').fill(code);
      await page.getByRole('button', { name: 'Verify' }).click();
      await expect(page.getByRole('heading', { name: 'Email verified' })).toBeVisible();
    });

    test('confirms a signup with the emailed link', async ({ page }) => {
      const address = newAddress();
      await page.goto('/');
      await page.getByLabel('Email').fill(address);
      await page.getByRole('button', { name: 'Sign up' }).click();

      const email = await waitForEmail(address, 'Confirm your email');
      const link = email.links.find((url) => url.includes('/verify'))!;

      await page.goto(link);
      await expect(page.getByRole('heading', { name: 'Email verified' })).toBeVisible();
    });

Run them
--------

.. code-block:: bash

    export MAILSAC_API_KEY=your_api_key
    npx playwright test

Every test uses its own address, so the tests can run in parallel. In GitHub Actions, save
the key as a repository secret and pass it to the test step:

.. code-block:: yaml

    - run: npx playwright test
      env:
        MAILSAC_API_KEY: ${{ secrets.MAILSAC_API_KEY }}
        MAILSAC_DOMAIN: yourteam.msdc.co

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

- `Playwright email testing in depth <https://blog.mailsac.com/playwright-email-testing/>`_:
  password resets, shared accounts and a full GitHub Actions workflow
- `One-time codes and magic links <https://mailsac.com/pages/test-otp-and-magic-link-emails/>`_
- :ref:`doc_guide_cypress` and :ref:`doc_guide_selenium`
