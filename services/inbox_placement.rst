.. meta::
   :description: Send one email to 22 real mailboxes at Gmail, Outlook, Yahoo and others and see
      whether it lands in the inbox, in a tab or in spam. With code for cURL, Node.js and Python.

.. _doc_inbox_placement:

Inbox Placement Test
====================

Send one email to 22 real mailboxes at Gmail, Google Workspace, Outlook, Microsoft 365, Yahoo,
iCloud, AOL, Proton Mail, GMX and Zoho. You see which of them put it in the inbox, in a tab such as
Promotions, or in spam, and what to fix.

.. image:: images/inbox_placement.jpg
   :alt: Result of an inbox placement test: the score, and the mailboxes at each provider with inbox, tab or spam
   :width: 640px

Run a test by hand
------------------

1. Open `Inbox Placement <https://mailsac.com/v2/inbox-placement>`__ and click *Start a test*.
2. Send your email to the addresses you see there, with the code in the subject or the text. Send it
   from the system that sends your real emails.
3. The results come in while you watch. Most mailboxes answer within a minute.

Run a test from code
--------------------

You need an API key. The free plan includes one: `make it here <https://mailsac.com/api-keys>`__ and
save it as the environment variable ``MAILSAC_API_KEY``.

.. tabs::
   .. tab:: cURL

      .. code-block:: bash

         # start a test: you get the addresses and a code
         curl -X POST -H "Mailsac-Key: $MAILSAC_API_KEY" \
           "https://mailsac.com/api/inbox-placement-tests"

         # send your email to them with the code in it, then get the result
         curl -H "Mailsac-Key: $MAILSAC_API_KEY" \
           "https://mailsac.com/api/inbox-placement-tests/TEST_ID"

   .. tab:: Node.js

      .. code-block:: javascript

         import { readFile } from "node:fs/promises";
         import nodemailer from "nodemailer";

         const url = "https://mailsac.com/api/inbox-placement-tests";
         const headers = { "Mailsac-Key": process.env.MAILSAC_API_KEY };

         const started = await fetch(url, { method: "POST", headers });
         if (!started.ok) throw new Error(await started.text());
         let test = await started.json();

         // send your email the way your app does, one to each address, with the code in it
         const smtp = nodemailer.createTransport(process.env.SMTP_URL);
         for (const to of test.addresses) {
           await smtp.sendMail({
             from: "Acme Store <orders@example.com>",
             to,
             subject: "Your order is on its way",
             html: `${await readFile("order.html", "utf8")}<p>${test.code}</p>`,
           });
         }

         for (let i = 0; i < 30 && test.status !== "done"; i++) {
           await new Promise((r) => setTimeout(r, 10_000));
           const res = await fetch(`${url}/${test._id}`, { headers });
           if (res.ok) test = await res.json();
         }
         const { reached, total, text } = test.summary; // reached: in the inbox or a tab
         if (reached < 0.9 * total) throw new Error(text);

   .. tab:: Python

      .. code-block:: python

         import os, time, requests

         url = "https://mailsac.com/api/inbox-placement-tests"
         headers = {"Mailsac-Key": os.environ["MAILSAC_API_KEY"]}

         started = requests.post(url, headers=headers)
         assert started.ok, started.text
         test = started.json()

         # your own function: send your email to test["addresses"], with test["code"] in the text
         send_my_email(to=test["addresses"], code=test["code"])

         for _ in range(30):
             if test["status"] == "done":
                 break
             time.sleep(10)
             res = requests.get(f"{url}/{test['_id']}", headers=headers)
             if res.ok:
                 test = res.json()

         result = test["summary"]  # reached: in the inbox or a tab
         assert result["reached"] >= 0.9 * result["total"], result["text"]

``SMTP_URL`` in the Node.js code is the server that sends your emails, for example
``smtps://user:password@smtp.example.com``.

The Node.js and Python code ends with an error if fewer than 90% of the mailboxes have your email in the
inbox or a tab.

Run it in GitHub Actions
------------------------

Save the Node.js code as ``placement.mjs`` and your key as the repository secret ``MAILSAC_API_KEY``. Save the
address and login of your mail server as the secret ``SMTP_URL``. You start this workflow by hand, because
each run uses one of your tests.

.. code-block:: yaml

   # .github/workflows/inbox-placement.yml
   on: workflow_dispatch
   jobs:
     email:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v4
         - uses: actions/setup-node@v4
           with:
             node-version: 22
         - run: npm install nodemailer
         - run: node placement.mjs
           env:
             MAILSAC_API_KEY: ${{ secrets.MAILSAC_API_KEY }}
             SMTP_URL: ${{ secrets.SMTP_URL }}

Let an AI agent do it
---------------------

Connect the :ref:`Mailsac MCP server <doc_mcp_server>` once. For Claude Code:

.. code-block:: bash

   claude mcp add mailsac -e MAILSAC_API_KEY=your-key -- npx -y @mailsac/mcp

Then ask, for example:

   Start a Mailsac inbox placement test, send our welcome email to it and tell me where it landed.

Read the result
---------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Field
     - What it says
   * - ``status``
     - ``waiting`` until the first copy arrives, then ``running``, and ``done`` when every mailbox has answered
   * - ``summary``
     - How many mailboxes put the email where: ``inbox``, ``tab``, ``spam``, ``missing``. ``reached`` is inbox and tabs together, ``text`` says it in a sentence
   * - ``results``
     - The same for each mailbox: ``provider``, ``landed`` and ``folder``
   * - ``checks``
     - SPF, DKIM, DMARC, blocklists and the spam filter, each with ``ok``, ``detail`` and ``fix``
   * - ``content``
     - What to fix in the email itself: links, images, HTML

A mailbox that has no email 30 minutes after the first one counts as missing.

What it uses
------------

A test counts when you start it. Cancel one that no email has reached yet, and you get it back. Free includes
1 test a month, Indie 3, Business and up 10. `10 more <https://mailsac.com/pages/email-spam-test/>`__ cost $10.

With auto-reload you don't run out in the middle of a build: when few are left, we buy the next 10 or 50 with your
card, up to a monthly limit you set. Turn it on `where you buy tests <https://mailsac.com/v2/inbox-placement/buy?show=auto-reload>`__.

All calls: `API reference <https://mailsac.com/docs/api#tag/Inbox-placement>`__
