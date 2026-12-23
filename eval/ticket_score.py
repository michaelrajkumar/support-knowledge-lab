"""Would this answer have avoided a support ticket?

Reads a docs-ai-checker answer-test report (JSON) and asks a judge model, for
every question: if a customer got this answer, could they solve the problem
themselves, or would they still contact support? Writes the per-question
verdicts and the overall deflection rate as JSON.

    python eval/ticket_score.py results/after-index-1.json --out results/after-index-1.tickets.json

Uses docs-ai-checker's LLM client, so it needs the same API key environment
variable as docs-ai-checker.
"""
import argparse
import json
from pathlib import Path

from docs_ai_checker.llm import DEFAULT_EFFORT, DEFAULT_MODEL, Claude as LLM, LLMError

JUDGE = """You judge customer-support answers for AdHarbor, an online advertising platform.

You get a customer's message and the answer a help assistant gave. Decide what the
customer would most likely do next:

- resolved: the answer tells them what is happening and exactly what to do (or that
  nothing needs doing). A typical customer would not contact support.
- partly: the answer helps but leaves an obvious gap (a missing step, a vague "check
  your settings", no timeline when the customer asked for one). Many customers would
  still contact support.
- ticket: the answer doesn't address the problem, is wrong, or says the information
  isn't available. The customer would contact support.

Judge only usefulness to the customer, not style. A correct "no, that isn't possible,
here's why" counts as resolved if it settles the question."""

SCHEMA = {
    "type": "object",
    "properties": {
        "outcome": {"type": "string", "enum": ["resolved", "partly", "ticket"]},
        "reason": {"type": "string"},
    },
    "required": ["outcome", "reason"],
    "additionalProperties": False,
}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("report", help="docs-ai-checker answer-test JSON report")
    ap.add_argument("--out", required=True)
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--effort", default=DEFAULT_EFFORT)
    args = ap.parse_args()

    report = json.loads(Path(args.report).read_text())
    llm = LLM(model=args.model, effort=args.effort)
    system = [{"type": "text", "text": JUDGE}]
    rows = []
    for i, r in enumerate(report["results"], 1):
        print(f"[{i}/{len(report['results'])}] {r['question']}")
        row = {"id": r["id"], "question": r["question"], "outcome": "error", "reason": None}
        if r.get("answer"):
            try:
                j = llm.ask_json(system, f"Customer message:\n{r['question']}\n\nAnswer given:\n{r['answer']}", SCHEMA)
                row.update(j)
            except LLMError as e:
                row["reason"] = str(e)
        rows.append(row)

    n = len(rows)
    counts = {k: sum(r["outcome"] == k for r in rows) for k in ("resolved", "partly", "ticket", "error")}
    out = {
        "source_report": Path(args.report).name,
        "model": llm.model,
        "total": n,
        **counts,
        "deflection_rate": round(100 * counts["resolved"] / n, 1) if n else 0.0,
        "results": rows,
    }
    Path(args.out).write_text(json.dumps(out, indent=2) + "\n")
    print(f"Deflection: {out['deflection_rate']}%  (resolved {counts['resolved']}, partly {counts['partly']}, "
          f"ticket {counts['ticket']}, errors {counts['error']}, of {n})")
    print(llm.usage.summary())


if __name__ == "__main__":
    main()
