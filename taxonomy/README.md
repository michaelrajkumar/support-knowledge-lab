# Knowledge taxonomy

The AdHarbor help centre is organised in three levels: **product area >
topic > article**. [taxonomy.yaml](taxonomy.yaml) is the single source of
truth, and `scripts/check_kb.py` fails if an article drifts from it.

## The tree

```text
Account
├── Setup ............ Create an account · Advertiser verification
├── Users ............ Add and remove users
├── Sign-in .......... Sign-in problems
└── Account status ... Suspended account
Billing
├── Payments ......... Payment failed · Payment methods
├── Charges .......... When you're charged · Refunds and credits
├── Documents ........ Invoices and receipts
└── Settings ......... Tax information
Campaigns
├── Setup ............ Create a campaign
├── Budget ........... Daily budget and spend
└── Delivery ......... Ads not showing
Policies
└── Ad review ........ Review process · Disapproved ads
Measurement
├── Conversions ...... Conversion tracking
└── Reports .......... Clicks and visits
```

## Design decisions

**Areas follow the product, not the support team.** The legacy help centre
(`kb-legacy/`) was split by who wrote it: a billing FAQ, an advertiser help
page, a policy page, and a troubleshooting page. "Payment failed" lived in
Troubleshooting, while "payment methods" lived in the Billing FAQ, so one
problem was split across two pages. In the new tree, everything about paying sits under **Billing >
Payments**.

**One article per contact driver.** Each of the top 10 drivers in the
[contact-driver analysis](../analysis/contact-drivers.md) maps to one primary
article (the `drivers` section of taxonomy.yaml). If a driver has no article,
the check script reports it.

**Topics stay shallow.** Two articles per topic at most, so the breadcrumb
tells the reader (and a retrieval system) what the article is about before
it's opened.

**Titles use the customer's words.** Customers write "payment failed", "ads
not showing", and "account suspended" (see the example messages in the
analysis), so those phrases are in the titles. Internal terms like
"delivery" stay at the topic level.

## Article metadata

Every article starts with front matter that both people and retrieval systems
can use:

| Field | Example | Used for |
|---|---|---|
| `title` | Fix a failed payment | The page heading and search results |
| `description` | One sentence on what the article covers | What a retrieval system reads to choose the page |
| `audience` | `billing-contact` | Filtering: only Admin and Billing users can act on billing articles |
| `product_area` | `billing` | Must match the article's area in the tree |
| `intent` | `troubleshoot` | `how-to`, `troubleshoot`, `explain`, or `policy` |
| `path` | Billing > Payments > Payment failed | Breadcrumb in the help centre (not a menu path in the product); must match the tree exactly |
| `last_reviewed` | 2026-12-23 | Spotting stale articles |

The allowed values for `audience` and `intent` are defined in taxonomy.yaml.

## Check it

```console
$ python scripts/check_kb.py
18 articles, 15 drivers, 0 problems
```
