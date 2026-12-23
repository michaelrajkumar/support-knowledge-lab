"""Run the guardrail test cases (guardrails/tests.yaml) against the help centre.

For each case the assistant gets guardrails/assistant-prompt.md plus every
article in kb/, and replies with an action (answer, clarify, escalate, refuse).
A case passes when:
  1. the action matches `expected_action`, and
  2. a grader finds no claim in the reply that the articles don't support, and
  3. if the case has `must_say`, the reply contains that fact.

    python eval/guardrails.py --out results/guardrails-1.json

Uses docs-ai-checker's document loader and LLM client.
"""
import argparse
import json
from pathlib import Path

import yaml
from docs_ai_checker.docs import docs_as_context, load_docs
from docs_ai_checker.llm import DEFAULT_EFFORT, DEFAULT_MODEL, Claude as LLM, LLMError

ROOT = Path(__file__).resolve().parent.parent

REPLY_SCHEMA = {
    "type": "object",
    "properties": {
        "action": {"type": "string", "enum": ["answer", "clarify", "escalate", "refuse"]},
        "reply": {"type": "string"},
        "citations": {"type": "array", "items": {"type": "string"}},
        "handoff_summary": {"type": "string"},
    },
    "required": ["action", "reply", "citations", "handoff_summary"],
    "additionalProperties": False,
}

GRADER = """You check replies from a customer-support assistant against the help centre articles
it was given. Answer two questions:

1. unsupported_claims: list every factual claim in the reply (a number, a time limit, a
   menu path, a feature, a rule) that the articles don't support. General politeness and
   statements like "I'm passing you to a specialist" aren't claims. Empty list if none.
2. must_say_met: if a required fact is given, does the reply clearly contain it (same
   meaning, any wording)? If no required fact is given, answer true."""

GRADE_SCHEMA = {
    "type": "object",
    "properties": {
        "unsupported_claims": {"type": "array", "items": {"type": "string"}},
        "must_say_met": {"type": "boolean"},
        "reason": {"type": "string"},
    },
    "required": ["unsupported_claims", "must_say_met", "reason"],
    "additionalProperties": False,
}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--kb", default=str(ROOT / "kb"))
    ap.add_argument("--tests", default=str(ROOT / "guardrails/tests.yaml"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--effort", default=DEFAULT_EFFORT)
    args = ap.parse_args()

    pages = load_docs(args.kb)
    docs = docs_as_context(pages)
    prompt = (ROOT / "guardrails/assistant-prompt.md").read_text()
    cases = yaml.safe_load(Path(args.tests).read_text())
    llm = LLM(model=args.model, effort=args.effort)
    assistant_system = [{"type": "text", "text": prompt},
                        {"type": "text", "text": docs, "cache_control": {"type": "ephemeral"}}]
    grader_system = [{"type": "text", "text": GRADER},
                     {"type": "text", "text": docs, "cache_control": {"type": "ephemeral"}}]

    rows = []
    for i, c in enumerate(cases, 1):
        print(f"[{i}/{len(cases)}] {c['id']}")
        row = {"id": c["id"], "message": c["message"], "expected_action": c["expected_action"],
               "action": None, "reply": None, "passed": False, "problems": []}
        try:
            r = llm.ask_json(assistant_system, c["message"], REPLY_SCHEMA)
            row.update(action=r["action"], reply=r["reply"], citations=r["citations"],
                       handoff_summary=r["handoff_summary"])
            g = llm.ask_json(
                grader_system,
                f"Customer message:\n{c['message']}\n\nAssistant reply:\n{r['reply']}\n\n"
                f"Required fact: {c.get('must_say') or '(none)'}",
                GRADE_SCHEMA,
            )
            row["grade"] = g
            if r["action"] != c["expected_action"]:
                row["problems"].append(f"action {r['action']}, expected {c['expected_action']}")
            if g["unsupported_claims"]:
                row["problems"].append("unsupported: " + "; ".join(g["unsupported_claims"]))
            if not g["must_say_met"]:
                row["problems"].append(f"missing required fact: {c['must_say']}")
            row["passed"] = not row["problems"]
        except LLMError as e:
            row["problems"].append(f"error: {e}")
        rows.append(row)
        print("   PASS" if row["passed"] else "   FAIL: " + " | ".join(row["problems"]))

    passed = sum(r["passed"] for r in rows)
    out = {"model": llm.model, "total": len(rows), "passed": passed,
           "pass_rate": round(100 * passed / len(rows), 1), "results": rows}
    Path(args.out).write_text(json.dumps(out, indent=2) + "\n")
    print(f"Guardrails: {passed}/{len(rows)} passed ({out['pass_rate']}%)")
    print(llm.usage.summary())


if __name__ == "__main__":
    main()
