---
title: Fix a failed payment
description: Why an AdHarbor card or bank payment fails, how long ads keep running, and how to pay the balance so ads don't stop.
audience: billing-contact
product_area: billing
intent: troubleshoot
path: Billing > Payments > Payment failed
last_reviewed: 2026-12-23
---

# Fix a failed payment

When AdHarbor can't charge your payment method, your account shows a red
**Payment failed** banner and the billing contact gets an email. This article
explains what happens next and how to fix it.

## What happens after a payment fails

- AdHarbor tries the same payment method again 1 day and 3 days after the
  first failure.
- If you added a backup payment method, AdHarbor charges the backup right away
  instead.
- Your ads keep running for 3 days after the first failure. If the balance is
  still unpaid after 3 days, AdHarbor pauses all ads until you pay.
- Unpaid balances never expire. Ads stay paused until the balance is paid.

## Common reasons a payment fails

| Reason | What to do |
|---|---|
| The card has expired | Add the new card. A replacement card with a new expiry date counts as a new card. |
| The bank declined an international online payment | Ask your bank to allow payments to "ADHARBOR\*ADS". AdHarbor charges from Ireland. |
| Not enough funds or credit limit reached | Pay with another method, or wait until funds are available and use **Pay now**. |
| The bank's security check (3-D Secure) wasn't completed | Use **Pay now** and complete the check in the window your bank opens. |

## Pay the balance

1. In AdHarbor, go to **Billing > Payment methods**.
2. Fix the failed method, or select **Add payment method** to add a different
   one and set it as **Primary**.
3. Go to **Billing > Summary** and select **Pay now**.
4. Choose the payment method and confirm.

The red banner disappears within 1 hour of a successful payment. If your ads
were paused, they restart automatically within 24 hours of the payment.

## Prevent future failures

Add a backup payment method in **Billing > Payment methods**. AdHarbor charges
the backup automatically when the primary method fails, so your ads don't
stop.

## If the payment still fails

If **Pay now** fails with two different payment methods, contact AdHarbor
support from **Help > Contact support** and include the payment reference shown in
**Billing > Transactions**.
