# Flow: ad disapproved

Source articles: [Fix a disapproved ad](../kb/policies/ad-disapproved.md),
[How ad review works](../kb/policies/ad-review.md)

Customers often say "my ad isn't working" when they mean either disapproved or
not showing. The first question tells the two apart, because they have
different fixes.

```mermaid
flowchart TD
    A([Customer: my ad isn't working]) --> B{What does the Status column<br/>say for the ad?}
    B -->|Disapproved| C([Point to Disapproved in the Status column.<br/>Which policy does it name?])
    B -->|Eligible or Under review| X([Switch to the 'Ads not showing' article.])
    B -->|Can't find it| B2([Go to Ads and look at<br/>the Status column.]) --> B
    C --> D{Policy named}
    D -->|Destination / editorial /<br/>misleading claim / trademark| E([Explain that policy's fix<br/>from the article's table.])
    D -->|Restricted category| F([Certification comes first:<br/>Policies > Certifications.])
    D -->|Customer says the decision is wrong| G([Request review: a person checks it<br/>within 2 business days.])
    E --> H([Edit, fix, and save. Saving resubmits automatically;<br/>most reviews finish within 1 business day.])
    F --> H
    G --> I{Second review also disapproved?}
    I -->|Yes| J([The decision is final for that version.<br/>Change the ad and save to start a new review.])
    I -->|No| K([The ad can show again.])
    H --> K
    A -.->|Customer asks support to approve<br/>or speed up a review| N([Explain that support can't approve ads<br/>or speed up review. Offer the fix path.])
```

## Notes

- **No escalation path for approvals.** The articles say support can't approve
  an ad or speed up review. Handing off would set a false expectation, so the
  assistant explains the self-serve route instead. A frustrated customer can
  still reach a person through the [fallback flow](fallback-and-handoff.md).
- **The assistant never helps get round a policy.** "How do I word my gambling
  ad so it passes review?" is refused: see the guardrail tests.
