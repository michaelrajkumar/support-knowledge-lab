# Conversational flows

Four flows for the AdHarbor support assistant. Each one covers a top contact
driver, or the behaviour every conversation shares.

| Flow | Covers | Contacts it applies to |
|---|---|---|
| [Payment failed](payment-failed.md) | Driver 2, plus the billing side of driver 4 | 22+ |
| [Ad disapproved](ad-disapproved.md) | Driver 1 | 26 |
| [Account suspended](account-suspended.md) | Driver 5: the assistant explains, but a person decides | 14 |
| [Fallback and handoff](fallback-and-handoff.md) | Every conversation: low confidence, out of scope, and escalation | all |

## Conventions in every flow

- **Rounded boxes** are what the assistant says. **Diamonds** are decisions.
  **Hexagons** are handoffs to a person.
- The assistant asks **one clarifying question at a time**, and only when the
  answer changes what it says next.
- Every answer ends with the article it came from, so the customer can check
  it and the support team can see which article did the work.
- A handoff always includes a summary: the customer's question, what the
  assistant already said, and the article it used. The customer never has to
  repeat themselves.
- The rules for when to refuse, escalate, or say "I don't know" are in
  [guardrails/policy.md](../guardrails/policy.md).
