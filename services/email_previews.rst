.. meta::
   :description: See your email in Gmail, Outlook, Yahoo and Apple Mail on computers and phones: 13
      pictures of one email, from code or from CI. With code for cURL, Node.js and Python.

.. _doc_email_previews:

Email Previews
==============

See your email as your customers see it: 13 pictures in Gmail, Outlook, Yahoo and Apple Mail, on
computers and phones, three of them in dark mode. It takes about a minute.

.. image:: images/email_previews.jpg
   :alt: One email in Apple Mail on iPhone in light and dark mode, on an Android phone and on an iPad
   :width: 640px

Preview an email by hand
------------------------

Open `Email Previews <https://mailsac.com/v2/email-previews/new>`__ and paste the HTML, or choose an
email that one of your inboxes received.

Preview an email from code
--------------------------

You need an API key. The free plan includes one: `make it here <https://mailsac.com/api-keys>`__ and
save it as the environment variable ``MAILSAC_API_KEY``. The Node.js and Python code saves every picture
as a file.

.. tabs::
   .. tab:: cURL

      .. code-block:: bash

         # order.html is your email, at least 1,000 characters
         curl -H "Mailsac-Key: $MAILSAC_API_KEY" \
           -d subject="Your order" --data-urlencode html@order.html \
           "https://mailsac.com/api/email-previews"

         # the pictures, with the _id from the first answer
         curl -H "Mailsac-Key: $MAILSAC_API_KEY" \
           "https://mailsac.com/api/email-previews/PREVIEW_ID"

   .. tab:: Node.js

      .. code-block:: javascript

         import { readFile, writeFile } from "node:fs/promises";

         const url = "https://mailsac.com/api/email-previews";
         const headers = { "Mailsac-Key": process.env.MAILSAC_API_KEY, "Content-Type": "application/json" };
         const html = await readFile("order.html", "utf8"); // at least 1,000 characters

         const started = await fetch(url, { method: "POST", headers, body: JSON.stringify({ subject: "Your order", html }) });
         if (!started.ok) throw new Error(await started.text());
         let email = await started.json();

         for (let i = 0; i < 30 && email.status !== "done"; i++) {
           await new Promise((r) => setTimeout(r, 10_000));
           const res = await fetch(`${url}/${email._id}`, { headers });
           if (res.ok) email = await res.json();
         }
         for (const { device, status, image } of email.previews) {
           if (status !== "ready") continue;
           const picture = await fetch(image, { headers });
           const type = picture.headers.get("content-type").split("/")[1]; // png or jpeg
           await writeFile(`${device}.${type}`, Buffer.from(await picture.arrayBuffer()));
         }
         if (email.ready < email.total) throw new Error(`Only ${email.ready} of ${email.total} pictures`);

   .. tab:: Python

      .. code-block:: python

         import os, time, pathlib, requests

         url = "https://mailsac.com/api/email-previews"
         headers = {"Mailsac-Key": os.environ["MAILSAC_API_KEY"]}
         html = pathlib.Path("order.html").read_text()  # at least 1,000 characters

         started = requests.post(url, headers=headers, json={"subject": "Your order", "html": html})
         assert started.ok, started.text
         email = started.json()

         for _ in range(30):
             if email["status"] == "done":
                 break
             time.sleep(10)
             res = requests.get(f"{url}/{email['_id']}", headers=headers)
             if res.ok:
                 email = res.json()

         for p in email["previews"]:
             if p["status"] == "ready":
                 picture = requests.get(p["image"], headers=headers)
                 kind = picture.headers["content-type"].split("/")[1]  # png or jpeg
                 pathlib.Path(f"{p['device']}.{kind}").write_bytes(picture.content)
         assert email["ready"] == email["total"], f"Only {email['ready']} of {email['total']} pictures"

To preview an email that Mailsac received, call
``POST /api/addresses/{email}/messages/{messageId}/previews`` instead.

Run it in GitHub Actions
------------------------

Save the Node.js code as ``previews.mjs`` and your key as the repository secret ``MAILSAC_API_KEY``. The
workflow runs when the email changes, because each run uses one of your previews.

.. code-block:: yaml

   # .github/workflows/email-previews.yml
   on: 
     pull_request:
       paths: ["order.html"]
   jobs:
     email:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v4
         - uses: actions/setup-node@v4
           with:
             node-version: 22
         - run: node previews.mjs
           env:
             MAILSAC_API_KEY: ${{ secrets.MAILSAC_API_KEY }}
         - uses: actions/upload-artifact@v4
           if: always()
           with:
             name: previews
             path: |
               *.png
               *.jpeg

Let an AI agent do it
---------------------

Connect the :ref:`Mailsac MCP server <doc_mcp_server>` once. For Claude Code:

.. code-block:: bash

   claude mcp add mailsac -e MAILSAC_API_KEY=your-key -- npx -y @mailsac/mcp

Then ask, for example:

   Preview emails/order.html with Mailsac and fix what looks broken.

The agent looks at the pictures, changes the HTML and previews it again. Each round uses one preview.

Which email apps
----------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - ``device``
     - Email app
   * - ``gmail_web``
     - Gmail on the web
   * - ``iphone_mail``
     - Apple Mail on iPhone
   * - ``iphone_mail_dm``
     - Apple Mail on iPhone, dark mode
   * - ``outlook_win``
     - Outlook for Windows
   * - ``outlook_win_dm``
     - Outlook for Windows, dark mode
   * - ``android_mail``
     - The mail app of an Android phone
   * - ``outlook_web``
     - Outlook on the web
   * - ``outlook_web_dm``
     - Outlook on the web, dark mode
   * - ``apple_mail``
     - Apple Mail on Mac
   * - ``outlook_2016``
     - Outlook 2016 for Windows
   * - ``outlook_mac``
     - Outlook for Mac
   * - ``ipad_mail``
     - Apple Mail on iPad
   * - ``yahoo_web``
     - Yahoo Mail on the web

What it uses
------------

Each run uses one preview and gives you all 13 pictures. Free includes 1 a month, Indie 2, Business and up 5.
`10 more <https://mailsac.com/pages/email-previews/>`__ cost $30.

With auto-reload, we buy the next 10 or 50 with your card when few are left, up to a monthly limit you set. Turn it on
`where you buy previews <https://mailsac.com/v2/email-previews/buy?show=auto-reload>`__.

All calls: `API reference <https://mailsac.com/docs/api#tag/Email-previews>`__
