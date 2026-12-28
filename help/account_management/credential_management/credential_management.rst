.. meta::
   :description: Manage Mailsac credentials: API keys, named keys, MFA, team user logins, root
      elevation, and SAML/SSO with Okta, Google Workspace or Microsoft Entra.

.. _Dashboard: https://mailsac.com/dashboard
.. _`Manage Account Details`: https://mailsac.com/account
.. _`REST API`: https://mailsac.com/api
.. _`API Keys and Users`: https://mailsac.com/api-keys
.. _`Team User Login`: https://mailsac.com/login-api-key
.. _`Standard Login`: https://mailsac.com/login
.. _`Pricing`: https://mailsac.com/pricing
.. _`SAML/SSO`: https://mailsac.com/v2/saml
.. _`SSO login page`: https://mailsac.com/v2/sso
.. _`Elevate to Root`: https://mailsac.com/v2/elevate

.. _doc_credential_management:

Credential Management
=====================

There are different ways to authenticate to Mailsac services depending
on the service being consumed.

- `Standard Login`_: Used to authenticate to Mailsac.com Website
- `Team User Login`_: Used to authenticate to Mailsac.com
  (available on `Business, Business+ and Enterprise Plans <Pricing_>`_)
- `API Key <API Keys and Users_>`_: Used to authenticate to the `REST API`_,
  :ref:`Email Capture <doc_email_capture>`, :ref:`POP3 <sec_reading_mail_pop3>`.
- POP3 Password: Used to authenticate to :ref:`POP3 Service <sec_reading_mail_pop3>`

.. _sec_password_change:

Password Change
---------------

An account password can be changed on the Website under
`Manage Account Details`_. If you have forgotten your password use the
`Password Reset Form <https://mailsac.com/password-reset>`_ to send a password
reset email.

Team users will need to contact the Primary Account Holder to :ref:`reset
their password <sec_sub_account_user_password_reset>`.

Multi-Factor Authentication (MFA)
---------------------------------

Multi-Factor Authentication (MFA) can be enabled on the account to add an
additional layer of security to the account. MFA can be enabled from the
`Manage Account Details`_ page on the Dashboard_.

.. figure:: dashboard_account_manage_mfa.png
   :align: center
   :width: 400px

   Enable Multi-Factor Authentication (MFA)

Select "Generate MFA" to generate a QR code that can be scanned by an
MFA application such as Google Authenticator or Authy. A secret key is
also provided that can be entered into the MFA application if the QR code cannot
be scanned. Recovery codes are provided that can be used to access the account if the MFA device is lost.

.. figure:: mfa_configuration.png
   :align: center
   :width: 400px

   MFA Configuration

You will prompted to confirm MFA is working by entering a code from the MFA
application. After confirming MFA is working, MFA will be enabled on the account.

You can also disable MFA from the `Manage Account Details`_ page.

.. _sec_api_key_management:

API Key Management
------------------

API keys are used to authenticate to the `REST API`_,
:ref:`Email Capture <doc_email_capture>`, :ref:`POP3 <sec_reading_mail_pop3>`.

API Keys can be created , regenerated, and deleted in the `API Keys and Users`_
section of the Dashboard_.

Multiple API Keys
^^^^^^^^^^^^^^^^^

For accounts on Business, Business+ or Enterprise plans, multiple API keys may be
created, each with a unique name.

Having multiple API keys enables:

* restricted access control
* usage monitoring
* separate API Keys for different testing environments

To create an API key, go to `API Keys and Users`_  and select "Manage Keys"
from the Dashboard_. Enter a name for the API Key and select
*Generate new API key*. API Keys may only be viewed once and are not
retrievable by the system. API Keys should be treated with the same security
considerations as a password.

.. figure:: add_named_key.png
   :align: center
   :width: 400px

   Create new API key

An API key can also create and delete API keys and domains, after you allow it for that key. See
:ref:`doc_manage_domains_and_api_keys`.

.. _sec_sub_account_user:

Team Users
----------

Team user accounts are restricted from a subset of Mailsac functionality:

- Account deletion
- Billing management
- API key management
- User management
- Custom domain management
- Receiving usage and analytics

Team user accounts can:

- Create enhanced email addresses
- Access and manage messages owned by the team including messages sent to enhanced email addresses and private custom domains
- Access the REST API

The team users feature is available on Business, Business+ and Enterprise Plans. If a team user
needs to access account management features, the root account can allow
temporary elevation to a :ref:`root account session <sec_team_user_root_elevation>`.

A team user's password serves both as the password to the Mailsac.com
website and the `REST API`_.

If the team user has turned on multi-factor authentication, the password works on
the website only. Create an API key for the `REST API`_.

Create Team User
^^^^^^^^^^^^^^^^^

Team users can be created from the Dashboard_ under
`API Keys and Users`_ by selecting "Manage Users"


.. figure:: ../create_user_login.png
   :align: center
   :width: 400px

   Create Team User Login

The password for the user login is automatically created. It can only
be viewed once.

.. figure:: ../user_login_credentials.png
   :align: center
   :width: 400px

   User Login Credentials

When logged into the website using a team user login, the user session
is restricted from:

- viewing and modifying payment information
- adding or removing API keys
- managing account features
- adding or removing custom domains

The root account can allow selected team users to temporarily elevate to a
root account session when they need to perform account administration.

Login Using a Team User
^^^^^^^^^^^^^^^^^^^^^^^^^

Use the `Team User Login`_ to sign into Mailsac as a team user.

- **Primary Account ID:** The primary account name used to sign up for Mailsac
- **User Name:** The name of the user login
- **Password:** The password for the user

.. figure:: ../login_using_sub_account_user.png
   :align: center
   :width: 400px

   Login using a Team User.

.. _sec_team_user_root_elevation:

Allow a Team User to Elevate to Root
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Root elevation lets an approved team user replace their current browser
session with a root account session. A root account session has full account
permissions, including access to billing, user management, API keys, custom
domains, and other sensitive account settings.

Root elevation is disabled by default and can only be enabled for team users.
It is not available for API keys that are only used for REST API access.

To allow a team user to elevate:

#. Sign in as the root account.
#. Open `API Keys and Users`_ from the Dashboard_.
#. Select "Manage Users".
#. Select "Edit" then "Manage" next to the team user login.
#. Enable "Allow this team user to elevate to root".
#. Select "Save".

After elevation is enabled, the team user can elevate from the website:

#. Sign in with the `Team User Login`_.
#. Select "Elevate to Root User" from the dashboard sidebar, or go directly to
   `Elevate to Root`_.
#. Re-enter the team user password.
#. If MFA is enabled for the team user, enter the MFA/TOTP code.
#. Select "Elevate to Root".

After a successful elevation, Mailsac redirects the browser to the dashboard
with root account permissions. To return to a restricted team user session, log
out and sign in again using the team user login.

Only enable elevation for team users who are trusted with full account access.
Successful root elevations are recorded in the account audit log.

.. _sec_sub_account_user_password_reset:

Reset Team User Password
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Team User passwords are generated automatically because they also
serve as an API key. In order to reset the Team password the user
can be recreated by selecting "Regenerate Password".
This can be done from `API Keys and Users`_

.. figure:: ../regenerate_sub_account_password.png
   :align: center
   :width: 400px

   Regenerate team user password.

Remove Team User
^^^^^^^^^^^^^^^^

Team users can be removed by clicking on the "Delete" button next to
the user login on the `API Keys and Users`_ page.

.. figure:: ../remove_sub_account.png
   :align: center
   :width: 400px

   Remove Team user.

.. _sec_saml_sso:

SAML/SSO Integration
--------------------

SAML provides a way for team users to authenticate using a third party
identity provider. Mailsac works with Okta, Google Workspace, and
Microsoft Entra. To use another identity provider, set it up with the same
SAML values.

- :ref:`Microsoft Entra SAML/SSO Configuration <doc_azure_ad_saml_configuration>`

SAML Setup
^^^^^^^^^^

Select `SAML/SSO`_ from the `Dashboard`_. Then click the button
"Generate SAML Service Provider".

.. figure:: ../saml/generate_saml.png
   :align: center
   :width: 400px

   Generate SAML Service Provider

The next screen will contain "Service Provider Info", which will be required by
your identity provider. The section "Identity Provider Settings" will be filled
in with information generated by your identity provider.

.. figure:: ../saml/saml_sso_settings.png
   :align: center
   :width: 400px

   SAML/SSO Settings

Next, configure your identity provider.

- `Google Workspace Custom SAML Application <https://support.google.com/a/answer/6087519?hl=en>`_
- `Okta Custom SAML Application <https://developer.okta.com/docs/guides/build-sso-integration/saml2/main/>`_
- `Microsoft Entra - Enterprise Application <https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal>`_

Adding SAML Users
^^^^^^^^^^^^^^^^^

Your identity provider can add and remove the users by itself: see
:ref:`doc_scim`.

To add them by hand, create a :ref:`team user <sec_sub_account_user>` with a
username that matches the name ID your SAML SSO provider returns. This is
typically the username used to authenticate to the identity provider. The user
can then login using SAML SSO.

.. figure:: ../saml/saml_sub_account.png
   :align: center
   :width: 400px

   Add a team user with the same name as returned by the identity provider

Removing SAML SSO Users
^^^^^^^^^^^^^^^^^^^^^^^

SAML SSO :ref:`team users <sec_sub_account_user>` can be removed by
clicking on the "Delete" button next to the user login on the `API Keys and Users`_
page.

Login as a SAML SSO User
^^^^^^^^^^^^^^^^^^^^^^^^

The `SSO login page`_, which can be accessed directly or found via the
`Standard Login`_, is used for SAML SSO logins.

.. figure:: ../saml/sso_standard_login.png
   :align: center
   :width: 400px

   Select "SSO Login" to login using SSO

Enter the Primary Account ID, which is the Mailsac username used to configure
SAML SSO, and the SSO email or User ID of the SSO user. Select
"Generate SSO link" to be redirected to the SSO provider's login page.

.. figure:: ../saml/saml_login_page.png
   :align: center
   :width: 400px

   Enter primary Mailsac account ID and SSO email or User ID and select "Generate SSO link"

Once the identity provider has authenticated the user, the user will be
redirected back the `Dashboard`_ completing the SAML SSO login process.
