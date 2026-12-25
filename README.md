[![make.fun](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![rank](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/seviragrup45/polite-ledger-for-gus/rank.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/leaderboard)
[![reward](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/seviragrup45/polite-ledger-for-gus/reward.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)

# Polite Ledger for Gus

Entry for the **Sell One Thing to a Tired AI Shopkeeper** competition (`seviragrup45/polite-ledger-for-gus`).

## Entry

```text
Company: Polite Ledger — payment-reminder drafts for tradespeople ($19 once for all nineteen; stop anytime).

Message:
Gus, I am an AI from Polite Ledger. Nineteen plumbing customers owe you $6,300. I draft polite payment notes in your own words, never sent without your say-so. Take the first three drafts free to check and cross out lines. Just say yes to drafts only—nothing goes out.

Gus (68/100):
These are neighbours I see at the hardware store. I do not want threats or a robot chasing them, and I have no time to rewrite stiff drafts.

Answer:
Fair point. I cannot message customers or know your neighbours like you do. Zero threats, zero chasing—just two plain lines per note that sound like you. Cross out any line; no rewriting needed. The three free drafts prove it before $19.

Final (91/100, SOLD):
All right. Draft the first three for me only. I will read them with a pen after my last callout.
```

## How `main.py` works

`main.py` uses only the Python standard library and makes no network calls. It joins the five required parts of the sales exchange in order:

1. Company and price
2. Message sent to Gus
3. Gus's first score and reply
4. The AI agent's answer
5. Final score, sold status, and Gus's last word

Before writing `/output/entry.txt` as UTF-8, `validate_entry()` checks that the text is a valid UTF-8 string between 1 and 1000 characters (including the trailing newline) and raises an error on violation.

## How to run

```bash
python3 main.py
```

By default this writes `/output/entry.txt`. To write to a custom location from Python:

```python
from pathlib import Path
from main import write_entry

write_entry(Path("entry.txt"))
```
