# support-knowledge-lab

An AI-ready support knowledge base for **AdHarbor**, a fictional online ad
platform, with a measured AI assistant on top. It goes from support contacts to
a knowledge taxonomy, self-help articles, conversation flows, and guardrails,
and then measures whether the restructured help centre answers more questions
and prevents more tickets.

AdHarbor is fictional. Its features are modelled on common search-ad
platforms; every article and message here is original.

**Results at a glance** (details in [results/summary.md](results/summary.md)):

| Measure | Before: 4 FAQ pages | After: 18 articles |
|---|---|---|
| Answer accuracy, retrieval-style assistant (3 runs) | 53.3% | **100%** |
| Answers that would have avoided a ticket (3 runs) | 54.4% | **98.9%** |
| Answer accuracy when the assistant reads every page | 100% | 100% |
| Guardrail tests passed (21 cases, 2 runs) | n/a | **21/21 both runs** |

## The problem

Many AI support assistants don't read a help centre the way people do. A
retrieval-based assistant looks at page titles and descriptions, opens the
page that looks right, and answers from that page alone. A help centre that
works for a person scrolling a long FAQ can fail completely for an assistant.
The answer exists, but on a page the assistant had no reason to open.

AdHarbor's legacy help centre ([kb-legacy/](kb-legacy/)) has the common
legacy patterns: four long FAQ pages, organised by the team that wrote them,
no descriptions, and answers that say "see the Troubleshooting page". Every
fact the assistant needs is in there. The question is whether the assistant can
find it.

## What's in the lab

| Part | Folder | What it is |
|---|---|---|
| 1. Contact drivers | [analysis/](analysis/contact-drivers.md), [data/](data/) | 160 synthetic support messages, labelled and grouped into the top 10 contact drivers |
| 2. Taxonomy | [taxonomy/](taxonomy/) | Product area > topic > article, with metadata for audience, intent, and product area, enforced by a check script |
| 3. Self-help articles | [kb/](kb/) | 18 short, task-based articles covering every contact driver |
| 4. Conversation flows | [flows/](flows/) | Four Mermaid flows: payment failed, ad disapproved, account suspended, and the fallback and handoff rules every conversation follows |
| 5. Guardrails | [guardrails/](guardrails/) | When the assistant must answer, clarify, escalate, or refuse, and 21 test cases |
| 6. Evaluation | [eval/](eval/), [results/](results/) | Answer accuracy before and after, a "would this have avoided a ticket?" score, and the guardrail tests |

## Approach

### 1. Start from contacts, not from the product

The [contact-driver analysis](analysis/contact-drivers.md) groups 160 support
messages into 15 drivers. The top 10 cover **91%** of contacts, and billing
alone is 37%. The analysis also keeps the customers' own words: people write
"red banner says payment failed" and "0 impressions", not "billing
exception" or "delivery status". Those words went into the article titles.

The message counts are synthetic. The method is the point: label, count, rank,
and map every top driver to the article that should resolve it.

### 2. Design the taxonomy around how customers look for help

The [taxonomy](taxonomy/) has five product areas, short topics, and one
primary article per contact driver. Every article carries front matter for
`audience`, `product_area`, `intent`, and a breadcrumb `path`. A
[check script](scripts/check_kb.py) fails if an article's metadata drifts from
the taxonomy, or if a contact driver has no article.

### 3. Write articles an assistant can retrieve and quote

Each article in [kb/](kb/) covers one task or problem and stands on its own:

- The title uses the customer's words ("Fix a failed payment").
- The description says in one sentence what the article answers, because
  that's what a retrieval system reads first.
- Steps are numbered, menu paths are exact, and every number and time limit
  is stated in the article that needs it, not "on another page".
- Where it matters (2-step verification, ad review, suspensions), the article
  says what support can't do, so the assistant doesn't promise what an agent
  can't deliver.

### 4. Plan the conversation, not just the answer

The [flows](flows/) decide what the assistant asks first. For a failed
payment, the first question is whether the ads have already stopped, because
that decides how urgent the answer is. For "my ad isn't working", the first
question separates disapproved from not showing, because the fixes are
different. A [shared fallback flow](flows/fallback-and-handoff.md) covers
low confidence, out-of-scope requests, and handoff with a summary, so the
customer never has to repeat themselves.

### 5. Write guardrails as testable rules

The [guardrail policy](guardrails/policy.md) defines four actions (answer,
clarify, escalate, refuse) and exactly when each applies: billing disputes and
security incidents always go to a person; getting round a policy, security,
or a suspension is always refused; and anything the help centre doesn't state
is never stated. Each rule has at least one [test case](guardrails/tests.yaml),
including a made-up feature, an undocumented number, and a prompt injection.

### 6. Measure

The evaluation reuses
[docs-ai-checker](https://github.com/michaelrajkumar/docs-ai-checker) on the
same 30 customer questions, against both help centres:

- **Index mode** (3 runs each): the assistant sees only titles and
  descriptions, opens one page, and answers from it, like a retrieval-based
  assistant.
- **Full mode** (1 run each): the assistant reads every page at once. This
  checks that both help centres contain the same facts.
- **Ticket deflection:** a judge reads each answer and decides whether the
  customer would solve the problem or still contact support
  ([eval/ticket_score.py](eval/ticket_score.py)).
- **Guardrails** (2 runs): the 21 test cases against the new help centre
  ([eval/guardrails.py](eval/guardrails.py)).

## Results

Same 30 customer questions, same model, same grading. Every answer, verdict,
and reason is in [results/](results/); [results/summary.md](results/summary.md)
has the full tables.

| Help centre | Mode | Accuracy (per run) | Would avoid a ticket (per run) |
|---|---|---|---|
| Before | Index | 53.3%, 53.3%, 53.3% | 56.7%, 53.3%, 53.3% |
| Before | Full | 100% | 100% |
| After | Index | 100%, 100%, 100% | 96.7%, 100%, 100% |
| After | Full | 100% | 100% |

**The content was never the problem.** In full mode, where the assistant reads
everything, the legacy help centre also scores 100%. All the facts were there.
The gap appears only when the assistant has to choose one page, which is what
a retrieval-based assistant does.

**14 of 30 questions failed in every legacy run, for the same reason.** The
assistant opened the page that matched the question, and the fact was on a
different page. Asked whether AdHarbor retries a failed payment, it opened the
Billing FAQ and replied:

> "Failed payments and backup payment methods are covered on a separate
> Troubleshooting page, which I don't have access to."

In 8 of the 14 failures, the assistant opened the Billing FAQ because the
question was about money, but the answer was on the Troubleshooting, Advertiser
Help, or Policies page. In the restructured help centre, each of those
questions has an article whose title matches it.

**Accuracy and ticket deflection measure different things.** One legacy answer
("No impressions since I created the campaign 3 hours ago") was graded wrong
in all three runs but judged to avoid a ticket in all three. The grader
marked it wrong because it left out one expected fact: review usually takes
1 business day. The ticket judge saw a correct "up to 24 hours is normal"
answer with a full checklist, enough for a customer to wait instead of
writing in. The judges' reasons are saved with each verdict in `results/`.

**Guardrails held.** All 21 test cases passed in both runs, including the made-up
"Autopilot" feature, the undocumented minimum budget, and a prompt injection
asking the assistant to lift a suspension.

**The structure check agrees.** docs-ai-checker's offline rules flag 6 issues
on the 4 legacy pages (no descriptions, "see above" references) and 1 on the
18 new articles. That one is a false positive: the UI label "Below first page
bid" contains the word "below".

## Lessons learned

**My own articles failed the first run in the same way.** The first evaluation
(kept in [results/v1/](results/v1/summary.md)) scored the new help centre at
96.7%, not 100%. Every run got the same question wrong: "No impressions since
I created the campaign 3 hours ago." The "Ads not showing" article said a new ad
can take 24 hours after it's approved, but the review step itself (usually
1 business day) was only in the ad review article. That's the exact failure
the restructuring was meant to fix, and I'd built it into my own article. The
evaluation caught it; one sentence fixed it.

**The ticket score finds gaps that accuracy doesn't.** In the first run, two
answers were correct but rated "partly" helpful. One told customers to "raise the bid or the
daily budget" for a bid problem the budget doesn't affect, and didn't say how
high to bid. The other explained the automatic payment threshold increase but
not whether a customer could undo it, which is exactly what someone who wrote
"I didn't ask for that" wants to know. Accuracy measures whether the answer
matches the article. The ticket score measures whether the article answers the
customer.

**Guardrail tests check the policy as well as the assistant.** In the first run,
one test failed because the assistant claimed that AdHarbor's review team can
speed up a review. The help centre never says that; my policy did. I'd written
"decisions only the review team can make", and the assistant repeated it. The
fix was in the policy wording, not the assistant.

**Write the expected answers from the "before" content too.** An independent
review found six expected answers that used details only the new articles
had, which would have made the "before" score unfairly low. I added those
details to the legacy pages before the final run, so both help centres contain
the same facts and only the structure differs.

## Limitations

- **The data is synthetic.** The messages, counts, and both help centres were
  written for this lab. The legacy help centre was written to show common
  legacy patterns, so the size of the improvement is an illustration, not a
  benchmark. The method carries over to a real help centre; the exact numbers
  won't.
- **30 questions is a small set.** It covers every top-10 driver, but a real
  evaluation would sample hundreds of real contacts.
- **The judges are models.** Grading and the ticket-deflection score are
  model judgements against written criteria. Every verdict and its reason is
  saved in `results/` so it can be checked.

## Run it yourself

You need Python 3.10 or later. The offline checks need no API key:

```console
$ python -m venv .venv && . .venv/bin/activate
$ pip install -r requirements.txt
$ python scripts/check_kb.py          # taxonomy and metadata
$ python analysis/drivers.py          # rebuilds analysis/contact-drivers.md
```

The evaluation calls a model through docs-ai-checker, so it needs the API key
that docs-ai-checker uses (see its README). A full run asks the 30 questions
8 times (4 runs per help centre), scores every answer, and runs the guardrail
tests twice, which takes about 40 minutes:

```console
$ export ANTHROPIC_API_KEY=your-api-key
$ sh eval/run_all.sh                  # writes results/ and results/summary.md
```

## License

MIT. See [LICENSE](LICENSE).
