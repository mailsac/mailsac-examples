
.. _doc_smtp_throttling:

Email Throttling
================

Messages sent to custom domains and enhanced addresses, held by customers
on a paid plan, are throttled differently than messages sent to public
addresses in the mailsac.com domain.

Most customers never notice throttling on custom domains and enhanced
addresses. It starts when a sender delivers thousands of messages per minute.

All emails received by Mailsac are subject to throttling to ensure system
availability for all customers, both paying and free.

Throttling on Public / Unowned Domains
--------------------------------------

Messages sent to public / unowned domains have a lower threshold for
throttling. This includes public @mailsac.com addresses and domains
that have been configured to deliver mail to Mailsac, but are :ref:`not
verified <doc_custom_domains>`.

To increase the throttling threshold an :ref:`Enhanced Address <doc_private_addresses>`
or :ref:`Verified Custom Domain <doc_custom_domains>` should be used.

Throttling on Enhanced Addresses or Custom Domains
--------------------------------------------------

Most customers sending to :ref:`Enhanced Addresses <doc_private_addresses>`
or a :ref:`Verified Custom Domain <doc_custom_domains>` will never
experience throttling.

How do I know if I'm Being Throttled?
-------------------------------------
There are two stages to throttling.

1. Message delivery is slowed
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

During this stage messages are processed increasingly slower based on
the number of emails received. This stage is done without customer notification.

Messages are delayed by up to about 1 minute.

2. The message is put off with a 450 error
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Mailsac SMTP server answers ``450 4.7.1 Message temporarily rate limited, please retry later``
when the number of messages has exceeded the throttling limits. Mail servers
try such a message again by themselves. When your own code delivers directly to
Mailsac, retry the delivery later.
