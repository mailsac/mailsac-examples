.. _doc_message_access_log:

Message Access Log: See Who Read Which Email
============================================

The message access log records who listed, read, downloaded or deleted the
email on your private domains and private addresses, and which forwarding
rules sent it on. It answers the question security teams and auditors ask
about a shared test inbox: who has seen this message?

It is included in every plan with team users: Business, Business+ and
Enterprise.

What Each Entry Shows
---------------------

.. csv-table::
   :header: "Column", "Content"
   :widths: 20, 60

   "When", "Date and time of the access"
   "Who", "The team user, API key, address password or main account that made the request"
   "IP", "The IP address the request came from"
   "Action", "For example listing an inbox, reading a message, downloading or deleting it"
   "Address", "The email address the message was sent to"
   "Message", "The ID of the message"
   "Detail", "Further information, for example the search that was used"

With :ref:`single sign-on <sec_saml_sso>` every tester has a login of their
own, so an entry names the person and not a shared password.

Turn the Log On
---------------

1. Sign in with the main account.
2. Open `Access Controls <https://mailsac.com/v2/enterprise-controls>`_ in the
   dashboard and go to "Message access log".
3. Turn the log on.

Reads on the website are recorded straight away. Reads with API keys that are
already in use follow within about 80 seconds.

Search and Export
-----------------

Filter the entries by address, by person or by action. Entries are kept for 90
days. Download up to 90 days at a time as CSV or JSON to keep them longer or to
load them into your own security tools.

Only the main account can see and export the log.

Related
-------

- :ref:`doc_scim` adds and removes testers from Okta or Microsoft Entra ID
- :ref:`doc_access_by_domain` limits each team to its own test domains
- :ref:`Recent activity <doc_recent_activity>` lists sign-ins and changes to the account
