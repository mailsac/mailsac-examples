.. meta::
   :description: Get the 6-digit code of an authenticator app over an API, so that an automated test can
      log in with two-factor authentication. With code for cURL, Node.js and Python.

.. _doc_authenticators:

Authenticator Codes for Tests
=============================

Does your login ask for the 6-digit code of an app like Google Authenticator? Get the code with one call
and your test can log in by itself.

Get the code in your test
-------------------------

You need an API key. The free plan includes one: `make it here <https://mailsac.com/api-keys>`__ and
save it as the environment variable ``MAILSAC_API_KEY``. Your app shows the authenticator's key beside the QR code when you turn on
two-factor authentication. Save it as ``AUTHENTICATOR_KEY``. Use an account that is only for tests.

.. tabs::
   .. tab:: cURL

      .. code-block:: bash

         curl -H "Mailsac-Key: $MAILSAC_API_KEY" \
           --data-urlencode "key=$AUTHENTICATOR_KEY" \
           "https://mailsac.com/api/authenticators/code"

   .. tab:: Node.js

      .. code-block:: javascript

         const res = await fetch("https://mailsac.com/api/authenticators/code", {
           method: "POST",
           headers: { "Mailsac-Key": process.env.MAILSAC_API_KEY, "Content-Type": "application/json" },
           body: JSON.stringify({ key: process.env.AUTHENTICATOR_KEY }),
         });
         if (!res.ok) throw new Error(await res.text());
         const { code, secondsLeft } = await res.json();

         console.log(code, secondsLeft);

   .. tab:: Python

      .. code-block:: python

         import os, requests

         res = requests.post(
             "https://mailsac.com/api/authenticators/code",
             headers={"Mailsac-Key": os.environ["MAILSAC_API_KEY"]},
             json={"key": os.environ["AUTHENTICATOR_KEY"]},
         )
         assert res.ok, res.text
         login = res.json()

         print(login["code"], login["secondsLeft"])

``secondsLeft`` says for how many more seconds the code works. The key isn't saved.

Save an authenticator
---------------------

Save an authenticator under `Authenticators <https://mailsac.com/v2/authenticators>`__ and your team sees
its code in the browser. A test then only needs its id, which you see under *Use in a test*:

.. code-block:: bash

   curl -H "Mailsac-Key: $MAILSAC_API_KEY" \
     "https://mailsac.com/api/authenticators/AUTHENTICATOR_ID/code"

What it uses
------------

Each code uses one operation. Every plan includes it.

All calls: `API reference <https://mailsac.com/docs/api#tag/Authenticators>`__
