.. _doc_access_by_domain:

Limit Users and API Keys to Domains, Require Single Sign-On
===========================================================

Several teams can share one Mailsac account without reading each other's test
email. These settings are under `Access Controls
<https://mailsac.com/v2/enterprise-controls>`_ in the dashboard, in every plan
with team users: Business, Business+ and Enterprise. Only the main account can
change them.

Access by Domain
----------------

Give a team user or an API key the list of domains and private addresses it may
use. It then can't see any other mail, address or setting of the account. Users
and keys without a list can use the whole account.

- Give the API key of each pipeline only the domain that pipeline tests with.
- Give an outside agency only the domain of the project it works on.
- With :ref:`SCIM <doc_scim>` the list can come from the groups in your identity
  provider.

An API key can also have an expiry date, an IP allowlist, or be read-only.

Require Single Sign-On
----------------------

"SSO-only sign-in" makes every team user sign in through your identity
provider. Team passwords stop working, and sessions that started with a password
end. The main account keeps its own login with two-factor authentication, so a
problem at your identity provider can't lock you out. API keys keep working for
your tests.

Set up :ref:`SAML single sign-on <sec_saml_sso>` and two-factor authentication
on the main account first.

Delete Test Email After a Set Time
----------------------------------

"Message retention" deletes messages automatically once they are older than the
number of days you choose, from 1 to 365. Each domain can have its own number.

Related
-------

- :ref:`doc_message_access_log` shows who read which email
- :ref:`doc_scim` adds and removes users automatically
