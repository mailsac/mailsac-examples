.. _doc_scim:

SCIM User Provisioning with Okta and Microsoft Entra ID
=======================================================

With SCIM 2.0 your identity provider adds, updates and removes Mailsac team
users by itself. A new tester gets access by joining a group in Okta or
Microsoft Entra ID. Someone who leaves the company loses it as soon as their
account is deactivated there.

SCIM is included in every plan with team users: Business, Business+ and
Enterprise. It works together with :ref:`SAML single sign-on <sec_saml_sso>`,
which signs the users in.

Set Up
------

1. Set up :ref:`SAML single sign-on <sec_saml_sso>` first.
2. Sign in with the main account and open `Access Controls
   <https://mailsac.com/v2/enterprise-controls>`_. Go to "User provisioning
   (SCIM)".
3. Copy the "Tenant URL", which is ``https://mailsac.com/scim/v2``.
4. Select "Create token" and copy the secret token. It is shown only once.
5. Enter both in your identity provider:

   - Microsoft Entra ID: open the Mailsac enterprise application, then
     "Provisioning", mode "Automatic". Enter the Tenant URL and the Secret
     Token, then select "Test Connection".
   - Okta: enable SCIM provisioning in the Mailsac app. Use the Tenant URL as
     the base URL, ``userName`` as the unique identifier and "HTTP Header" as
     the authentication mode, with the token as bearer token.

6. Assign the users or groups that should have access.

The ``userName`` has to be the same as the name ID your identity provider sends
for single sign-on, usually the email address.

Each active user counts toward the number of users in your plan.

What Happens When a User Changes
--------------------------------

.. csv-table::
   :header: "In your identity provider", "At Mailsac"
   :widths: 35, 65

   "User assigned", "A team user is created. They sign in through single sign-on, there is no password"
   "User deactivated", "All their sessions end immediately, and their secret stops working within about 80 seconds"
   "User removed", "The team user is deleted"
   "User added to a group", "They get the domains that the group may read"

Every one of these changes is written to the account's
:ref:`recent activity <doc_recent_activity>`.

Give Each Group Its Own Domains
-------------------------------

Groups you push from your identity provider appear under "Group access". Enter
the test domains that each group may read. From then on users see only the mail
of their groups' domains, and a user in no such group sees nothing.

.. csv-table::
   :header: "Group", "Domains"
   :widths: 30, 50

   "QA Checkout", "checkout-qa.example.com"
   "QA Mobile", "mobile-qa.example.com, mobile-dev.example.com"

Supported by the API
--------------------

Users and Groups with create, read, replace, patch and delete, filters with
``eq``, and the ``ServiceProviderConfig``, ``ResourceTypes`` and ``Schemas``
endpoints. Bulk operations and password changes are not used.

Related
-------

- :ref:`doc_message_access_log` shows who read which email
- :ref:`doc_access_by_domain`
