.. meta::
   :description: Read signup codes, magic links and password-reset emails in Playwright, Cypress
      and Selenium tests: guides, the Mailsac npm client, Cypress plugin and MCP server.

.. _doc_automated_tests:

Automated Tests
===============

An automated test can sign up with a new Mailsac address, wait for the email your
application sends, then use the code or link in it. Any address at ``@mailsac.com``
or in your :ref:`custom domain <doc_custom_domains>` can receive mail; there is
nothing to create first. You need an API key from the
`API keys page <https://mailsac.com/api-keys>`_.

Guides
------

- :ref:`doc_guide_playwright`
- :ref:`doc_guide_cypress`
- :ref:`doc_guide_selenium`
- :ref:`doc_wait_for_email`: one call that answers with the text, links and codes
- :ref:`doc_authenticators`: log in with two-factor authentication
- `One-time codes and magic links <https://mailsac.com/pages/test-otp-and-magic-link-emails/>`_:
  the same two tests in Playwright, Cypress, Python and Selenium (Java)

Checking the email itself
-------------------------

- :ref:`doc_spam_check`: its spam score, SPF, DKIM, DMARC and blocklists, and what to fix
- :ref:`doc_inbox_placement`: whether it lands in the inbox, in a tab or in spam
- :ref:`doc_email_previews`: 13 pictures of it in Gmail, Outlook, Yahoo and Apple Mail
- :ref:`doc_html_checker`: what breaks in Gmail, Outlook and Apple Mail

Packages
--------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - npm package
     - Use it for
   * - `@mailsac/api <https://www.npmjs.com/package/@mailsac/api>`_
     - Calling the `REST API <https://mailsac.com/docs/api>`_ from JavaScript or TypeScript
   * - `@mailsac/cypress <https://www.npmjs.com/package/@mailsac/cypress>`_
     - Waiting for an email in a Cypress test and reading its code or link
   * - `@mailsac/mcp <https://www.npmjs.com/package/@mailsac/mcp>`_
     - Giving an AI coding agent test inboxes. See :ref:`doc_mcp_server`
