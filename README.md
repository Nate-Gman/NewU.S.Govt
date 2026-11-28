# The New United States — in plain words

A government runs on four things it takes from the people under it:
**their time, their trust, their needs, and their attention.** This
folder contains one program — `NewU.S..py` — that prices what the
current order takes ($3.84 trillion a year), designs the government
that returns it, and proves the numbers on every run.

## The 30-second version

| Today | This design |
|---|---|
| 15.9B hours of your time taken free | Hours booked + capped; 7.2B returned |
| 73% of needs priced past refusal | 49% — floored at cost |
| Betrayal proven, then no forum | 39% deterred; bonded; forum guaranteed |
| Attention farmed — $1.17T/yr | Taxed; $409.7B/yr returned |
| A vote every few years | Verifiable + recallable + the Life Vote |
| Power never expires | Every rule sunsets unless re-earned |
| **−$3.84T/yr** in drag | **+$1.75T/yr** net — ~$5,156/person ($1.11T conservative) |
| Freedom index 0.31 | 0.86 |

## How it works — one loop

1. **A say you can check** — verifiable ballots, recall, a continuous
   Life Vote; the count verifies the vote and cannot name the voter.
2. **Law with a deadline** — single subject, stated reason, 10-year
   sunset; a learning loop expires what misses its stated effect.
3. **Conduct that pays** — the Corps Code makes right conduct the
   measured, bonded, *paid* conduct; betrayal-for-promotion is a charge.
4. **An economy split where refusal splits** — needs floored at cost
   (+15% cap) below, free markets above; the attention siphon booked.
5. **Watchers that can't be bought** — a funded Fourth Branch, five
   guard layers multiplying to 1.35% residual risk, martial exemption
   closed.
6. **The public as owner** — 15% public stake + universal share →
   $412.5B/yr of dividends, ~$3,125/household; $754.7B/yr retires the
   debt by year 30.

The loop's result: $3.84T/yr of drag → $1.86T recovered → $102.8B cost
→ **$1.75T/yr net** — not borrowed, priced. And it is not a transfer
story: the recovery is value already being produced — hours worked,
needs paid, attention harvested — returned to the people producing it.
Restoring refusal re-hardens the demand the nation trades on
(downtrade index 0.231 → 0.048). Money itself is only a claim on
production — valid to the degree the claim can be refused — so the
model prices real resources (hours, the basket, production), never
nominal dollars; and needing less money is a gain, not a data error
(self-provision relief: $181.4B/yr). Claims priced only by claims —
mined crypto, the secondary ticker — are power bills handed along:
the model books a claim redeemed out of production, and books a
recycled claim as nothing. Fiat is the receipt, not the engine — a
nation prospers on what it produces and whether its people can
refuse; money is only the accounting of that.

## Run it

```
python NewU.S..py            # the report + the window of views
python NewU.S..py --why      # the plain-language case (start here)
python NewU.S..py --glossary # every term defined, with its live value
python NewU.S..py --money    # the money ledger: claims priced, discipline proven
python NewU.S..py --charts   # the design vs today's America — six PNG graphs
python NewU.S..py --selftest # the program proves itself — 209 checks
```

No install beyond Python itself — the window uses tkinter, which ships
with Python; without a display the same views render to `nus_ui.html`.

## What's in the folder

| File | What it is |
|---|---|
| `NewU.S..py` | The whole engine — every figure derives from stated inputs inside it |
| `OVERVIEW.md` | The tour — opens with **READ THIS FIRST — In Plain Words** |
| `newgovernment.md` | The charter — the full reasoning, derived line by line |
| `REFERENCE.md` | Every view rendered to text — the program's complete contents as a document (regenerate: `--export-docs REFERENCE.md`) |
| `state.json` | The complete solved state, machine-readable |
| `charts/` | Six PNG graphs — the design rated against today's America (regenerate: `--charts`) |
| `README.md` | This file |

## Why the numbers can be trusted

Every figure derives from stated inputs written in the engine itself.
An audit refuses to pass a run that lies: conservation must close,
leftovers are reported instead of hidden, impossible inputs void the
result outright, and 35 break-flags each remove one protection to prove
the system notices. `--selftest` re-checks every derivation on every run.
