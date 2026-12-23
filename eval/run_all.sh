#!/bin/sh
# Run the whole evaluation. Needs ANTHROPIC_API_KEY (docs-ai-checker's model client).
#   before = kb-legacy/ (4 long FAQ pages), after = kb/ (18 task-based articles). Same facts in both.
#   index mode x3 (retrieval: pick one page from titles + descriptions, answer from it), full mode x1.
set -e
cd "$(dirname "$0")/.."
R=results
for kb in before after; do
  dir=kb; [ $kb = before ] && dir=kb-legacy
  for run in 1 2 3; do
    docs-ai-checker answer-test --docs $dir --questions eval/questions.yaml --mode index \
      --report $R/$kb-index-$run.json > $R/$kb-index-$run.txt
    python eval/ticket_score.py $R/$kb-index-$run.json --out $R/$kb-index-$run.tickets.json
  done
  docs-ai-checker answer-test --docs $dir --questions eval/questions.yaml --mode full \
    --report $R/$kb-full-1.json > $R/$kb-full-1.txt
  python eval/ticket_score.py $R/$kb-full-1.json --out $R/$kb-full-1.tickets.json
done
for run in 1 2; do
  python eval/guardrails.py --out $R/guardrails-$run.json
done
python eval/summarize.py
