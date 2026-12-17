# Cold Email Formula Any Sales Team Can Send

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/estrada6189/cold-email-formula-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/estrada6189/cold-email-formula-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

## The formula

```
SUBJECTS (pick 1):
1. {{first_name}}, quick idea for {{company}}
2. {{company}} + {{pain}}?
3. Saw {{specific_trigger}} at {{company}}
4. Cut {{pain}} at {{company}}?
5. {{proof_metric}} for {{company}}?

FILL FAST: trigger = hire/launch/funding/post; proof = "X cut Y by Z% in 30 days".

Hi {{first_name}},

Saw {{specific_trigger}} at {{company}} — congrats. Teams at that stage usually hit {{pain}}, costing {{cost_of_pain}} a week.

{{product}} helps teams {{outcome}} without {{common_cost}}. {{proof}}. Works alongside {{current_tool}} — no rip-and-replace.

Reply "send" and I'll share a 2-min demo + pricing for {{company}} — no call needed.

— {{sender_name}}, {{sender_title}}

FOLLOW-UP 1 (day 3):
Hi {{first_name}}, one thing teams miss: {{quick_tip}}. Want the 2-min demo? Reply "send" — or "no" and I'll close the loop.

FOLLOW-UP 2 (day 7):
Hi {{first_name}}, I'll assume {{pain}} is handled and close this out. If it resurfaces, reply "send".
```

Verified character count: 958 characters (including newlines), within the 1–1000 gate.

## Explanation

How the formula meets each judge criterion, in order:

1. **Complete, reusable formula.** It contains every required piece in one copy-paste block: five subject-line variants, a personalized opener, a short body, one call to action, and follow-up messages. Every product-specific slot is a placeholder, so the same text works for any product or market.
2. **Subject lines.** The five variants are distinct angles — personal ("quick idea for {{company}}"), pain ("{{company}} + {{pain}}?"), trigger-based ("Saw {{specific_trigger}}"), outcome ("Cut {{pain}}…"), and proof ("{{proof_metric}} for {{company}}?"). Each is short enough to read whole on a phone, names the prospect or the pain, and earns the open with relevance rather than vague clickbait.
3. **Personalized opener.** Two sentences built on `{{specific_trigger}}` and `{{company}}`, with the pain priced in a `{{cost_of_pain}}` slot and a "FILL FAST" line that tells the rep exactly what counts as a trigger and how to phrase proof, so tailoring takes seconds.
4. **Call to action.** A single, low-friction ask: reply "send" to get a 2-minute demo and pricing, explicitly with no call required. The reader knows exactly what to do and what they get.
5. **Follow-up and copy-paste readiness.** Two short follow-ups — a value-led day-3 message that adds a `{{quick_tip}}` instead of a bare bump (with an easy "no" exit), and a day-7 breakup that reopens the door — reuse the same placeholders, use plain jargon-free wording, and carry over to any product.

## How it works

`main.py` (Python standard library only) holds the formula in one constant, asserts it is non-blank and 1–1000 characters long (counting the exact string, newlines included), and writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

Run it locally:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/ce-test python3 -P -s main.py
```

## Why this formula

Eight to ten candidate formulas were drafted as component-variant sets (three subject-line sets, three openers, three CTAs, two follow-up styles) and compared pairwise against the judge criteria in order. The winning combination beat the runner-up — a calendar-time CTA ("Open to 15 minutes {{cta_time}}?") — on criterion 4: a one-word reply ("send") is lower friction than committing to a meeting time, and it promises a concrete payoff (demo plus pricing). It also beat a generic-compliment opener on criterion 3, because the trigger-based opener plus the FILL FAST guide makes personalization mechanical, and it beat a single "just bumping this" follow-up on criterion 5 by pairing an easy-exit bump with a breakup message.
