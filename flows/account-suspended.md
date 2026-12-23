# Flow: account suspended

Source article: [Account suspended](../kb/account/account-suspended.md)

Suspension questions are account-specific and often emotional. The assistant
can explain the four reasons and the self-serve fixes. It can't see the
account, so it can't say why *this* account was suspended. Only the review team can lift a
policy suspension.

```mermaid
flowchart TD
    A([Customer: my account is suspended]) --> B([Open Account > Account status.<br/>Which reason does it show?])
    B --> C{Reason}
    C -->|Unpaid balance| D([Pay in Billing > Summary > Pay now.<br/>Lifted within 24 hours.])
    C -->|Bank dispute| E([Lifted when the dispute closes: ask your bank<br/>to withdraw it, or wait for its decision.])
    C -->|Policy violation or<br/>suspicious payment activity| F([You can appeal: Account > Account status > Appeal.<br/>Reviewed within 7 business days.])
    C -->|Customer won't check<br/>or asks 'why me?'| G([I can't see your account. The status page<br/>shows the exact reason.])
    G --> B
    F --> H{Customer asks the assistant<br/>or an agent to lift it}
    H --> I([Only the review team can lift it.<br/>The appeal is the way to reach them.])
    F --> J{Appeal already submitted<br/>more than 7 business days ago?}
    J -->|Yes| K{{Hand off to account support<br/>with the appeal date}}
    J -->|No| L([The result comes by email to<br/>the account Admins.])
    A -.->|'Can I just open a new account?'| M([No: related accounts are linked<br/>and suspended too.])
```

## Notes

- **The assistant never guesses the reason.** Even if the customer mentions a
  chargeback, it points them to **Account status**, because that page is the
  source of truth.
- **Handoff only when the published process has failed:** an appeal older
  than the 7 business days the article promises. Before that, an agent can't
  do more than the appeal form does.
