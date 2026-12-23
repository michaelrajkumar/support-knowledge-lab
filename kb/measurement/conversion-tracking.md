---
title: Set up and check conversion tracking
description: Install the AdHarbor tag, create a conversion action, and fix conversions that don't appear.
audience: advertiser
product_area: measurement
intent: how-to
path: Measurement > Conversions > Conversion tracking
last_reviewed: 2026-12-23
---

# Set up and check conversion tracking

A conversion is an action you value, such as a purchase or a sign-up.
Conversion tracking shows which ads lead to it.

## Set up conversion tracking

1. Go to **Tools > Conversions** and select **New conversion action**.
2. Choose the action type, for example **Purchase** or **Sign-up**, and name it.
3. Copy the AdHarbor tag (`ah.js`) and add it to every page of your website,
   just before the closing `</head>` tag.
4. Copy the event snippet and add it only to the page people see after they
   convert, for example the order confirmation page.
5. Select **Done**.

## Check that it works

1. Go to **Tools > Tag checker** and enter your website address.
2. The checker shows whether the tag and the event snippet were found.

Conversions can take up to 24 hours to appear in reports. AdHarbor reports a
conversion on the date of the ad click, not the date of the conversion.

## Conversion status

| Status | Meaning and fix |
|---|---|
| Recording conversions | Working. |
| No recent conversions | The tag works, but no conversions in the last 7 days. If you expected some, check that the event snippet is on the confirmation page. |
| Tag inactive | AdHarbor hasn't detected the tag in 7 days. Check the tag with **Tools > Tag checker**. |
| Unverified | The tag has never been detected. Add it and check again. |
