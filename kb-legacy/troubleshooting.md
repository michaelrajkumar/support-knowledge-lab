# Troubleshooting

Having problems? Try the solutions on this page before contacting support.

## Payments

If a payment fails you'll see a red Payment failed banner and the billing
contact gets an email. AdHarbor tries the same method again 1 day and 3 days later.
If you have a backup payment method, AdHarbor charges that straight away instead,
so it's a good idea to add one in Billing > Payment methods. Ads keep
running for 3 days after the first failure and are then paused until the
balance is paid; unpaid balances don't expire.

Reasons include an expired card (a replacement card with a new expiry date is
a new card, so add it), your bank declining an international online payment
(ask them to allow ADHARBOR*ADS, which charges from Ireland), not enough funds
or credit limit, or the 3-D Secure check not being completed.

To pay, fix the method or add a new one and make it Primary in Billing >
Payment methods, then go to Billing > Summary > Pay now, choose the method and
confirm. The banner disappears within an hour, and paused ads restart within 24
hours. If Pay now fails with two different methods, contact support with the
payment reference from Billing > Transactions.

## Signing in

Forgot password: click Forgot password? on the sign-in page and enter your
email. The link is valid for 1 hour. Check spam if nothing arrives in 10
minutes, then request a new one.

New phone / lost 2-step verification: use a backup code (Try another way >
Backup code, each works once), or ask another Admin to remove you and invite
you again. If you have no backup codes and no other Admin, use the recovery
form at adharbor.example/recover, which takes
3–5 business days because AdHarbor checks your identity. Support can't turn off
2-step verification over chat, email or phone, even for the owner.

If you think someone else signed in, reset your password straight away, go to
Account > Security > Sign out everywhere, remove anyone you don't know from
Account > Users, and contact support choosing Security problem.

## My ads aren't showing

First, don't keep searching for your ad: if you see it many times without
clicking, AdHarbor stops showing it to you. Use Tools > Ad preview instead, which
shows whether your ad would appear for a search term and location without
counting as an impression. Then check: any red banner about billing or
suspension (see above and the Policies page); the Status column in Ads should
say Eligible (Under review means not checked yet, Disapproved means a policy
problem); the campaign and ad group must be Enabled rather than Paused or
Ended; the ad schedule must include the current time in the account time zone
and the locations must include where you are; Below first page bid means your
bid is too low to show on the first page of results, so point to the status
to see the first page bid estimate and raise the bid to at least that (the
daily budget doesn't affect this status); Low search volume means too few
searches, so add broader keywords. New ads can take up to 24 hours to start
showing after becoming Eligible.

## Conversions

To set up tracking go to Tools > Conversions > New conversion action, choose
the type (e.g. Purchase or Sign-up) and name it, add the AdHarbor tag (ah.js)
to every page just before </head>, add the event snippet only on the page
people see after converting, such as the order confirmation, and click Done.
You can test with Tools > Tag checker. Conversions take up to 24 hours to show
and are reported on the click date, not the conversion date. Statuses:
Recording conversions means it works; No recent conversions means none in 7
days, so check the event snippet if you expected some; Tag inactive means no
tag seen in 7 days; Unverified means the tag has never been seen.
