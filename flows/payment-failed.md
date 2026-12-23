# Flow: payment failed

Source article: [Fix a failed payment](../kb/billing/payment-failed.md)

The customer's urgency depends on one fact: whether their ads have already
stopped. So that's the first clarifying question.

```mermaid
flowchart TD
    A([Customer: my payment failed]) --> B{Are your ads still running,<br/>or already paused?}
    B -->|Still running| C([Ads keep running for 3 days after the first failure.<br/>AdHarbor retries after 1 and 3 days.])
    B -->|Paused| D([Ads restart within 24 hours<br/>of a successful payment.])
    B -->|Not sure| D
    C --> E{Do you know why it failed?}
    D --> E
    E -->|Card expired| F([Add the new card in Billing > Payment methods<br/>and make it Primary.])
    E -->|Bank declined it| G([Ask your bank to allow ADHARBOR*ADS.<br/>AdHarbor charges from Ireland.])
    E -->|Don't know| H([Common causes: expired card, bank block on<br/>international payments, not enough funds, 3-D Secure.])
    F --> I([Then go to Billing > Summary > Pay now.])
    G --> I
    H --> I
    I --> J{Did Pay now work?}
    J -->|Yes| K([Suggest a backup payment method so it<br/>doesn't happen again. Cite the article.])
    J -->|Failed with 2 different methods| L{{Hand off to billing support<br/>with the payment reference}}
    J -->|Customer says the charge itself is wrong| M{{Hand off: billing dispute}}
```

## Notes

- **Why ask about paused ads first:** "Still running" means the customer has
  up to 3 days, and the tone can be calm. "Paused" means the ads have already
  stopped, so the assistant goes straight to the fix. "Not sure" is treated
  like "Paused": the fix is the same, and it's the safer assumption.
- **Escalation trigger:** the article says to contact support after **Pay
  now** fails with two different methods. The assistant follows the same rule,
  so it doesn't send people to an agent who would only repeat the article.
- **Dispute branch:** if the customer says the charge is wrong rather than
  failed, the flow leaves this path. Disputes always go to a person (see the
  guardrails).
