.. meta::
   :description: Check the HTML of an email from code or CI: what breaks in Gmail, Outlook and Apple
      Mail, broken links and images, and template fields that were not filled in.

.. _doc_html_checker:

HTML Email Checker
==================

Find what breaks in Gmail, Outlook, Apple Mail and other email apps before you send: HTML and CSS they
don't show, broken links and images, and template fields that were not filled in. Every point comes with
the line and how to fix it.

.. image:: images/html_checker.jpg
   :alt: Result of the HTML email checker: 6 things to fix, for each email app, with the line in the HTML
   :width: 640px

Check an email by hand
----------------------

Paste the HTML into the `HTML email checker <https://mailsac.com/html-check>`__. You don't need an
account for that.

Check an email from code
------------------------

You need an API key. The free plan includes one: `make it here <https://mailsac.com/api-keys>`__ and
save it as the environment variable ``MAILSAC_API_KEY``. The Node.js and Python code fails when there is something to fix, so it can stop a build.

.. tabs::
   .. tab:: cURL

      .. code-block:: bash

         # order.html is your email
         curl -H "Mailsac-Key: $MAILSAC_API_KEY" \
           -d subject="Your order" --data-urlencode html@order.html \
           "https://mailsac.com/api/email-checks"

   .. tab:: Node.js

      .. code-block:: javascript

         import { readFile } from "node:fs/promises";

         const res = await fetch("https://mailsac.com/api/email-checks", {
           method: "POST",
           headers: { "Mailsac-Key": process.env.MAILSAC_API_KEY, "Content-Type": "application/json" },
           // add template: true if the file still has fields like {{first_name}}
           body: JSON.stringify({ subject: "Your order", html: await readFile("order.html", "utf8") }),
         });
         if (!res.ok) throw new Error(await res.text());
         const { summary, findings } = await res.json();

         for (const { level, title, fix } of findings) console.log(level, title, fix);
         if (summary.fix > 0) throw new Error(summary.text);

   .. tab:: Python

      .. code-block:: python

         import os, pathlib, requests

         res = requests.post(
             "https://mailsac.com/api/email-checks",
             headers={"Mailsac-Key": os.environ["MAILSAC_API_KEY"]},
             # add "template": True if the file still has fields like {{first_name}}
             json={"subject": "Your order", "html": pathlib.Path("order.html").read_text()},
         )
         assert res.ok, res.text
         report = res.json()

         for f in report["findings"]:
             print(f["level"], f["title"], f["fix"])
         assert report["summary"]["fix"] == 0, report["summary"]["text"]

With ``"template": true`` fields such as ``{{first_name}}`` don't count as something to fix. Use it for a
template that isn't filled in yet. Links with made-up example data that lead nowhere count as broken.

To check an email that Mailsac received, call
``POST /api/addresses/{email}/messages/{messageId}/checks`` instead.

Run it in GitHub Actions
------------------------

Save the Node.js code as ``check-email.mjs`` and your key as the repository secret ``MAILSAC_API_KEY``.

.. code-block:: yaml

   # .github/workflows/check-email.yml
   on: [pull_request]
   jobs:
     email:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v4
         - uses: actions/setup-node@v4
           with:
             node-version: 22
         - run: node check-email.mjs
           env:
             MAILSAC_API_KEY: ${{ secrets.MAILSAC_API_KEY }}

Let an AI agent do it
---------------------

Connect the :ref:`Mailsac MCP server <doc_mcp_server>` once. For Claude Code:

.. code-block:: bash

   claude mcp add mailsac -e MAILSAC_API_KEY=your-key -- npx -y @mailsac/mcp

Then ask, for example:

   Check emails/order.html with Mailsac and fix what breaks in Gmail and Outlook.

Read the result
---------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Field
     - What it says
   * - ``summary``
     - ``fix`` is the number of things to fix, ``notes`` the number of warnings, ``text`` says it in a sentence
   * - ``findings``
     - Each problem with ``level`` (``fix`` or ``note``), ``title``, ``detail``, ``fix``, the ``apps`` it concerns and ``where`` it is in the HTML
   * - ``links``, ``images``
     - Every address in the email and whether it works
   * - ``passed``
     - What is fine

Links that would do something, such as confirming an address or ending a subscription, are not opened.

What it uses
------------

Each check uses one operation. Every plan includes it, up to 3,000 checks a day.

All calls: `API reference <https://mailsac.com/docs/api#tag/HTML-email-checker>`__
