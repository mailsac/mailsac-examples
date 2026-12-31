.. meta::
   :description: Check an email for spam from code: a score from 0 to 10 with SpamAssassin, SPF, DKIM,
      DMARC and blocklists, and what to fix. With code for cURL, Node.js and Python.

.. _doc_spam_check:

Spam Checker
============

Send an email to a Mailsac address and get its spam score from 0 to 10, where 10 is best. You also see
its SpamAssassin points, SPF, DKIM, DMARC, the blocklists its server is on, and how to fix each problem.

.. image:: images/spam_check.jpg
   :alt: Result of the spam checker: 5.1 out of 10, what it lost points for and how to fix it
   :width: 640px

Check an email by hand
----------------------

Open the `Spam Checker <https://mailsac.com/spam-check>`__ and send your email to the address you see
there. The result opens a few seconds after it arrives. You don't need an account for that.

Check an email from code
------------------------

You need an API key. The free plan includes one: `make it here <https://mailsac.com/api-keys>`__ and
save it as the environment variable ``MAILSAC_API_KEY``.

Your app sends its email to any address at ``mailsac.com``. There is nothing to create first. The
code waits for the email and then asks for its score.

.. tabs::
   .. tab:: cURL

      .. code-block:: bash

         ADDRESS="check-$(uuidgen)@mailsac.com"
         echo $ADDRESS  # let your app send its email there

         # wait up to 45 seconds for the newest email
         curl -H "Mailsac-Key: $MAILSAC_API_KEY" \
           "https://mailsac.com/api/addresses/$ADDRESS/messages/wait?timeout=45"

         # its spam score, with the _id from the first answer
         curl -H "Mailsac-Key: $MAILSAC_API_KEY" \
           "https://mailsac.com/api/addresses/$ADDRESS/messages/MESSAGE_ID/spam-check"

   .. tab:: Node.js

      .. code-block:: javascript

         const address = `check-${crypto.randomUUID()}@mailsac.com`;
         const inbox = `https://mailsac.com/api/addresses/${address}/messages`;
         const headers = { "Mailsac-Key": process.env.MAILSAC_API_KEY };
         const get = async (path) => {
           const res = await fetch(`${inbox}/${path}`, { headers });
           if (!res.ok) throw new Error(await res.text());
           return res.json();
         };

         const since = new Date().toISOString();
         // let your app send its email to address, then:
         const email = await get(`wait?timeout=45&since=${since}`);
         const check = await get(`${email._id}/spam-check`);

         console.log(check.score, check.text);
         if (check.score < 8) throw new Error(check.text); // passes with 8 of 10 or more

   .. tab:: Python

      .. code-block:: python

         import os, uuid, requests
         from datetime import datetime, timezone

         address = f"check-{uuid.uuid4()}@mailsac.com"
         inbox = f"https://mailsac.com/api/addresses/{address}/messages"
         headers = {"Mailsac-Key": os.environ["MAILSAC_API_KEY"]}

         def get(path):
             res = requests.get(f"{inbox}/{path}", headers=headers)
             assert res.ok, res.text
             return res.json()

         since = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
         # let your app send its email to address, then:
         email = get(f"wait?timeout=45&since={since}")
         check = get(f"{email['_id']}/spam-check")

         print(check["score"], check["text"])
         assert (check["score"] or 0) >= 8, check["text"]  # passes with 8 of 10 or more

Addresses at ``mailsac.com`` are public inboxes. For emails that hold real data use a
:ref:`custom domain <doc_custom_domains>`.

Let an AI agent do it
---------------------

Connect the :ref:`Mailsac MCP server <doc_mcp_server>` once. For Claude Code:

.. code-block:: bash

   claude mcp add mailsac -e MAILSAC_API_KEY=your-key -- npx -y @mailsac/mcp

Then ask, for example:

   Send our welcome email to a Mailsac address, check it for spam and fix what costs points.

Read the result
---------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Field
     - What it says
   * - ``score``
     - From 0 to 10. 10 is best
   * - ``text``
     - The result in a sentence
   * - ``lost``
     - What was taken off the 10 points, with ``for`` and ``points``
   * - ``sender``
     - SPF, DKIM, DMARC, the server's name and blocklists, each with ``ok``, ``detail`` and ``fix``
   * - ``spam``
     - What SpamAssassin finds: its ``score`` and the ``rules`` behind it. The lower, the better
   * - ``content``
     - What to fix in the subject, text, links, images and HTML

What it uses
------------

Each email uses four operations: three to wait for it and one to check it. Every plan includes it, up to
3,000 checks a day. Emails from :ref:`Email Capture <doc_email_capture>` get no check of SPF, DKIM and DMARC, because they
don't come from your real mail servers.

All calls: `API reference <https://mailsac.com/docs/api#tag/Spam-check>`__
