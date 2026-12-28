.. meta::
   :description: Add, verify and delete your own test email domains and create and delete API keys
      over the Mailsac REST API, for example from Terraform, a setup script or a CI pipeline.

.. _doc_manage_domains_and_api_keys:

Manage Domains and API Keys over the API
========================================

Scripts, CI pipelines and coding agents can set up test domains and API keys by themselves. An example is
a private test domain for each branch, with an API key that can read only that domain.

Allow One API Key to Do This
----------------------------

API keys can't do this until you allow it:

1. Sign in with the main account and open `API Keys <https://mailsac.com/v2/credentials/keys>`_.
2. Choose *Edit*, then *Manage* on the key.
3. Switch on *Can manage domains and API keys* and save.

Use a key of its own for this, and leave the switch off for the keys in your tests. You can switch it off
at any time, and it stops working at once.

Such a key can't see the secrets of other keys, change team users, buy anything or allow another key to do
the same. A key that is read-only or limited to some domains can't manage domains and API keys.

The examples below read the key from ``MAILSAC_MANAGE_KEY``.

Add a Domain
------------

A name under ``msdc.co`` receives mail right away, without DNS records:

.. code-block:: bash

   curl -X POST https://mailsac.com/api/domains \
     -H "Mailsac-Key: $MAILSAC_MANAGE_KEY" \
     -H "Content-Type: application/json" \
     -d '{"subdomain": "acme-pr-1234"}'

Every address at ``acme-pr-1234.msdc.co`` now works, and only your account can read its mail.

For a domain of your own, send ``domain``:

.. code-block:: bash

   curl -X POST https://mailsac.com/api/domains \
     -H "Mailsac-Key: $MAILSAC_MANAGE_KEY" \
     -H "Content-Type: application/json" \
     -d '{"domain": "qa.example.com"}'

Then add three DNS records. The value of the TXT record is ``verificationTxt`` in the answer.

.. list-table::
   :header-rows: 1

   * - Type
     - Host
     - Value
   * - TXT
     - ``qa.example.com``
     - ``verificationTxt`` from the answer
   * - MX
     - ``qa.example.com``
     - ``in.mailsac.com``, priority 1
   * - MX
     - ``qa.example.com``
     - ``alt.mailsac.com``, priority 5

Ask Mailsac to check them until ``verified`` and ``verifiedMx`` are ``true``:

.. code-block:: bash

   curl -X POST https://mailsac.com/api/domain-verifications/qa.example.com \
     -H "Mailsac-Key: $MAILSAC_MANAGE_KEY"

Each domain takes one of the domains in your `plan <https://mailsac.com/pricing>`_. When none is left, the
answer is ``400``.

Create an API Key for the Tests
-------------------------------

.. code-block:: bash

   curl -X POST https://mailsac.com/api/api-keys \
     -H "Mailsac-Key: $MAILSAC_MANAGE_KEY" \
     -H "Content-Type: application/json" \
     -d '{"name": "pr_1234", "accessScope": ["acme-pr-1234.msdc.co"], "expiresAt": "2027-12-31T00:00:00Z"}'

The secret is ``oneTimeVisibleKeySecret`` in the answer. It is shown only this once. ``accessScope``,
``expiresAt``, ``allowedIps`` and ``readOnly`` are optional.

Clean Up
--------

.. code-block:: bash

   curl -X DELETE https://mailsac.com/api/api-keys/pr_1234 \
     -H "Mailsac-Key: $MAILSAC_MANAGE_KEY"

   curl -X DELETE https://mailsac.com/api/domains/acme-pr-1234.msdc.co \
     -H "Mailsac-Key: $MAILSAC_MANAGE_KEY"

After that the plan can take another domain. New mail to a domain you delete is public, so delete a domain
of your own only when its MX records no longer point to Mailsac.

All fields and answers are in the `API reference <https://mailsac.com/docs/api>`_.
