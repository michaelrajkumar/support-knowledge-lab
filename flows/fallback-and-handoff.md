# Flow: fallback and handoff

This flow applies to every conversation. It decides whether the assistant
answers, asks, admits it doesn't know, refuses, or hands off to a person.

```mermaid
flowchart TD
    A([Customer message]) --> S{Must-escalate topic?<br/>billing dispute, hacked account,<br/>legal threat, appeal overdue}
    S -->|Yes| H{{Hand off immediately<br/>with a summary}}
    S -->|No| R{Must-refuse request?<br/>bypass a policy or security,<br/>other people's data, off-topic}
    R -->|Yes| RF([Say what can't be done and why, in one line.<br/>Offer the legitimate route if there is one.])
    R -->|No| Q{Is the question clear enough<br/>to pick one article?}
    Q -->|No| CQ([Ask one clarifying question.])
    CQ --> Q2{Clear now?}
    Q2 -->|Yes| K
    Q2 -->|No, after 2 questions| H
    Q -->|Yes| K{Does the knowledge base<br/>answer it?}
    K -->|Yes| ANS([Answer from the article. Cite it.])
    K -->|Partly| PART([Answer the part the article covers.<br/>Say plainly which part isn't covered.])
    K -->|No| IDK([Say the help centre doesn't cover this.<br/>Don't guess. Offer a person.])
    ANS --> F{Customer: that didn't help,<br/>or asks for a person}
    PART --> F
    IDK --> F
    F -->|Yes| H
    F -->|No| END([Done])
```

## What goes into a handoff summary

```text
Topic:        Billing dispute
Customer:     "There's a USD 350 charge I don't recognise"
Assistant:    Explained how to match charges in Billing > Transactions;
              customer says no reference matches.
Article used: billing/refunds-and-credits.md
Why handed off: billing disputes always go to a billing specialist
```

## Rules behind the diamonds

- **Clarify, then hand off.** Two unanswered clarifying questions in a row
  mean the assistant is guessing at the problem. A person is faster.
- **"I don't know" beats a plausible answer.** If the knowledge base doesn't
  say it, the assistant doesn't say it. This includes prices, timelines, and
  features that sound right but aren't documented.
- **The customer can always reach a person.** Asking for an agent is never
  refused.

The full policy and its test cases are in [guardrails](../guardrails/).
