.. meta::
   :description: Wait for a signup, password-reset or login email with one API call and get its text,
      links and one-time codes. With code for cURL, Node.js and Python.

.. _doc_wait_for_email:

Wait for an Email
=================

One call answers as soon as the email arrives, with its text, links and one-time codes. Your test doesn't
have to ask again and again.

Test a sign-up email
--------------------

You need an API key. The free plan includes one: `make it here <https://mailsac.com/api-keys>`__ and
save it as the environment variable ``MAILSAC_API_KEY``.

.. tabs::
   .. tab:: cURL

      .. code-block:: bash

         # answers as soon as an email is in the inbox, after 45 seconds at the latest
         curl -H "Mailsac-Key: $MAILSAC_API_KEY" \
           "https://mailsac.com/api/addresses/signup-test-4821@mailsac.com/messages/wait?timeout=45"

   .. tab:: Node.js

      .. code-block:: javascript

         const address = `signup-${crypto.randomUUID()}@mailsac.com`;
         // sign up in your app with this address, then:

         const res = await fetch(`https://mailsac.com/api/addresses/${address}/messages/wait?timeout=45`, {
           headers: { "Mailsac-Key": process.env.MAILSAC_API_KEY },
         });
         if (!res.ok) throw new Error(await res.text());
         const email = await res.json();

         console.log(email.subject, email.codes[0], email.links);

   .. tab:: Python

      .. code-block:: python

         import os, uuid, requests

         address = f"signup-{uuid.uuid4()}@mailsac.com"
         # sign up in your app with this address, then:

         res = requests.get(
             f"https://mailsac.com/api/addresses/{address}/messages/wait?timeout=45",
             headers={"Mailsac-Key": os.environ["MAILSAC_API_KEY"]},
         )
         assert res.ok, res.text
         email = res.json()

         print(email["subject"], email["codes"][:1], email["links"])

Every address at ``mailsac.com`` already exists, so a new one for each test needs no setup. These inboxes
are public. For emails that hold real data use a :ref:`custom domain <doc_custom_domains>`.

Complete tests: :ref:`Playwright <doc_guide_playwright>`, :ref:`Cypress <doc_guide_cypress>` and
:ref:`Selenium <doc_guide_selenium>`.

Wait for the right email
------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Parameter
     - What it does
   * - ``timeout``
     - How many seconds to wait, from 1 to 50. If nothing arrives in time, the answer is ``404``. Call again to keep waiting
   * - ``subject``
     - Only an email whose subject contains this text
   * - ``from``
     - Only an email whose sender's name or address contains this text
   * - ``since``
     - Only an email received at or after this time (ISO 8601). Use it when a test sends to the same address more than once

Read the result
---------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Field
     - What it says
   * - ``codes``
     - Numbers and short codes that look like one-time codes, the most likely first
   * - ``links``
     - Every link in the email
   * - ``text``
     - The email as plain text
   * - ``subject``, ``from``, ``received``
     - Subject, sender and time
   * - ``_id``
     - For further calls, such as the :ref:`spam check <doc_spam_check>`

Let an AI agent do it
---------------------

Connect the :ref:`Mailsac MCP server <doc_mcp_server>` once. For Claude Code:

.. code-block:: bash

   claude mcp add mailsac -e MAILSAC_API_KEY=your-key -- npx -y @mailsac/mcp

Then ask, for example:

   Sign up for a new account on http://localhost:3000 and confirm it by email.

What it uses
------------

A call that returns an email uses three operations. A call that finds none uses one. Up to 50 calls of an
account can wait at the same time.

All calls: `API reference <https://mailsac.com/docs/api#tag/Email-Messages-API>`__
