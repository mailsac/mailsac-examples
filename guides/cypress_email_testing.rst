.. meta::
   :description: Test signup codes, magic links and password-reset emails in Cypress with the
      official Mailsac plugin. It waits for the email and reads its code or link.

.. _doc_guide_cypress:

Test Email with Cypress
=======================

Cypress can't open an inbox. Let your app send its email to a new Mailsac address. The
`@mailsac/cypress <https://www.npmjs.com/package/@mailsac/cypress>`_ plugin waits for the
email and reads its code or link.

You need Cypress 16 and a free `Mailsac API key <https://mailsac.com/api-keys>`_.

Install the plugin
------------------

.. code-block:: bash

    npm install --save-dev @mailsac/cypress

Register it in ``cypress.config.js``. The API key stays in Node.js and never reaches the browser.

.. code-block:: javascript

    const { defineConfig } = require('cypress');
    const { createMailsacTasks } = require('@mailsac/cypress/node');

    module.exports = defineConfig({
      e2e: {
        baseUrl: 'http://localhost:3000', // your app
        setupNodeEvents(on, config) {
          on('task', createMailsacTasks()); // reads MAILSAC_API_KEY
          return config;
        },
      },
    });

Add the command to ``cypress/support/e2e.js``:

.. code-block:: javascript

    import '@mailsac/cypress/commands';

Write the tests
---------------

Save this as ``cypress/e2e/signup.cy.js``. Change the selectors, the button names and the
subject to match your app. A password-reset test works the same way: request the reset, wait
for the email and open its link.

.. code-block:: javascript

    import { extractCode, extractLink } from '@mailsac/cypress';

    // A new address for every test. There is nothing to create first.
    const newAddress = () =>
      `signup-${Date.now()}-${Cypress._.random(1e9)}@mailsac.com`;

    function signUp(address) {
      const receivedAfter = new Date().toISOString();
      cy.visit('/');
      cy.get('input[name=email]').type(address);
      cy.contains('button', 'Sign up').click();
      return cy.mailsacWaitForMessage({
        email: address,
        subjectIncludes: 'Confirm your email',
        receivedAfter,
        timeoutMs: 60_000,
      });
    }

    it('confirms a signup with the emailed code', () => {
      signUp(newAddress()).then((message) => {
        cy.get('input[name=code]').type(extractCode(message));
      });
      cy.contains('button', 'Verify').click();
      cy.contains('h1', 'Email verified');
    });

    it('confirms a signup with the emailed link', () => {
      signUp(newAddress()).then((message) => {
        cy.visit(extractLink(message, { origin: Cypress.config('baseUrl'), pathname: '/verify' }));
      });
      cy.contains('h1', 'Email verified');
    });

``extractCode`` finds a six-digit code. For other formats, pass a pattern, for example
``extractCode(message, { pattern: 'Code: ([A-Z0-9]{8})', group: 1 })``.

Run them
--------

.. code-block:: bash

    export MAILSAC_API_KEY=your_api_key
    npx cypress run

Every test uses its own address, so specs can run in parallel. In GitHub Actions, save the
key as a repository secret and pass it to the test step as ``MAILSAC_API_KEY``.

Keep test email private
-----------------------

Anyone can read a public ``@mailsac.com`` inbox, so use made-up data there. For codes and
links that work on a real account, use an address at your own
:ref:`custom domain <doc_custom_domains>`. A subdomain such as ``yourteam.msdc.co`` needs no
DNS changes and is included in every paid plan. Put your domain in ``newAddress`` in place of ``mailsac.com``.

If the email doesn't arrive
---------------------------

- Open https://mailsac.com/inbox/ followed by the address to see what arrived.
- Check that your app sent the email to that exact address, and that the subject matches.
- A 401 means the API key is wrong. A 429 means the account has used its operations
  for the month.
- :doc:`Missing Email </help/missing_mail>` lists the other causes.

More
----

- `Cypress email testing in depth <https://mailsac.com/pages/cypress-email-testing/>`_:
  password resets, ``cy.request`` without the plugin, and parallel runs
- `One-time codes and magic links <https://mailsac.com/pages/test-otp-and-magic-link-emails/>`_
- :ref:`doc_guide_playwright` and :ref:`doc_guide_selenium`
