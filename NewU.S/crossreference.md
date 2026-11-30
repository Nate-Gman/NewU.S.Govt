# crossreference.md — every doc claim, its engine home, its proof

*Docs rev 2026-11-29*

> **What this file is:** the mapping between what the .mds say and what
> `NewU.S..py` computes. Every item in the documentation set is listed
> with where it lives in the engine — a constant, a view, a flag, an
> export field — or its explicitly-stated status when no engine line
> exists *by design*. The last column is the check that catches drift:
> each row's proof is a command or a selftest check, never an assertion.
>
> The rule this file enforces is the project's own: **every claim is
> either derived by the engine or marked as stated doctrine** — and now
> both halves are enumerable inside the program itself.

---

## 1. The derived layer — every figure the docs cite, engine-derived

| Doc claim | Engine home | Verified by |
|---|---|---|
| $3.84T/yr drag → $1.86T recovered → $102.8B cost → +$1.75T net (+$1.11T conservative) | `solve()` → `state.national` | `--report` · selftest "the docs' headline numbers match the live solve" |
| freedom 0.31 → 0.86 (9 components, geometric) | `state.freedom` | `--compare` · check "freedom is the #1 priority" |
| submission 0.73 → 0.49 · downtrade 0.231 → 0.048 | `state.submission` / `state.downtrade` | `--compare` · component checks |
| RII 0.94 (six pillars) | `state.audit` pillars | check "RII" pillar checks; RII_MIN_PASS = 0.75 |
| Clearing wage $16.21/hr | `state.fairness` | `--fairness` · "clearing wage = the at-cost basket / the working year" |
| Basket $18,180/person at-cost vs $24,700 market ($1.33T wedge) | `NEEDS`, `state.floor` | `--floor` · wedge checks |
| Floor $897B gross / $47.4B net increment | `state.floor` | "floor increment = provision - existing transfers" |
| Dividends $412.5B/yr (~$3,125/hh) | `state.sovereign` | `--sovereign` · dividend checks |
| Treasury capture $754.7B/yr → debt retired yr 30, ≤60% GDP yr 14 | `DEBT`, `state.debt` | `--debt` · debt checks |
| Capture residual 1.35% · dossier residual 2.52% | `state.guard` / `state.security` | `--guards`, `--security` · product-form checks |
| Siphon $1.17T/yr · autonomy $181.4B relief + $32.3B offset vs $12B | `ATTENTION`, `state.autonomy` | `--siphon` · autonomy checks |
| China: 8.7× per-capita, 7.7× freedom, −$1.31T net vs ours +$1.75T | `CHINA_BENCHMARK`, `state.china` | `--china` · benchmark checks |
| PSS: 22.9× its $76.5B/yr swing | `PSS_BENCHMARK`, `state.hybrid` | `--hybrid` · "progress exceeds PSS" |
| 21/21 downfalls countered, each live | `DOWNFALLS` (each `check` field run on solved state) | `--downfalls` · "21/21" + per-counter break-checks |
| 35 break-flags, 18 void / 17 warn | argparse flags re-solved in `_flag_rows` | each flag's own selftest check |
| 213 selftest derivations | `selftest()` | itself — and "docs carry this run's check count" |

## 2. The stated layer — doctrines asserted, now enumerable in-engine

`STATED_DOCTRINES` (SECTION 1, after `DOWNFALLS`) mirrors GAPS.md's
register inside the engine — every doctrine the .mds assert without
derivation, each with its source and the measurement that would close
it. Views: `--doctrines` · the **Doctrines** tab (ui_tabs) · the
**Overall** ledger's stated-inputs block · `state.json` field
`stated_doctrines`. The vocabulary also lands in `--glossary` under
"THE DOCTRINE WORDS" — footing, stated doctrine, mannerism, unmodeled,
seam, declared limit, moving vote, the three doors, service credit,
forced help, negation gate.

| Doctrine | Source | Status | Proof |
|---|---|---|---|
| Party is behavior | `newgovernment.md` §VIB | STATED | `--doctrines` · export field |
| All must behave / mannerisms | §VIB | STATED | same |
| Success = needs met + surplus | §VIB | STATED | same |
| Anti-gaming / digital goods | §VIB + §VA | STATED (compulsive hours derived inside the 86.1B) | same |
| The moving vote | §VIB + `setupguide.md` §4 | STATED | same |
| Migration arithmetic (illustrative per-state numbers) | §VIB + guide §4.2 | STATED — actual margins pulled per target | same |
| Transition, not overthrow — the greater good | §VIB + guide §4.2/§6 | STATED | same |
| The two-doors rule (destination never fused with sentence) | §IV + §IIIE | STATED — separation enforced by rule | same |
| The little red hen | §VIB | STATED (burden measured — 86.1B engineered hours derived) | same |
| Employment as means | §VIC | STATED (unwind derived: submission 0.73→0.49) | same |
| The disarmed instruments | §VIC | STATED (counters derived: stakes, floor, booked-as-nothing) | same |
| Prosperity state — offered door | §IV | STATED + parameters UNMODELED | same |
| Justice by service — owed door | §IIIE | STATED + parameters UNMODELED | same |
| Service credit — earned door | §IV | STATED + parameters UNMODELED | same |
| Cheap state / control variable | §IIID | STATED (stake figures derived) | same |
| Forced-help military ethic | `Militarycodeofethics.md` | STATED + logistics UNMODELED | same |
| The weapon aphorism ("a weapon needs an instrument and a target that cannot refuse") | §VIC | STATED — the design's closing line | same |
| The optimality claim, bounded | `OVERVIEW.md` optimal section | STATED — four defeat conditions named | same |
| The three-kind footing (anchored / stated / derived) | README "The footing", OVERVIEW "The footing", BRIEF honest bounds, charter §XII + §XIII.B | STATED discipline — anchored inputs itemized in the fact base; stated inputs adjustable; everything else derived | the fact-base table in §XIII.B · each anchored constant in `NATION`/`TIME_DRAG`/`BETRAYAL`/`NEEDS`/`ATTENTION` |
| The transition-path optimality argument | `setupguide.md` §0 "Why this path is the optimal one" | STATED — four priced reasons (statutory, net-positive year one, county entry, interdependency), each tracing to derived figures or written appendices | `--lifecycle` (+$85.8B yr one, +$8.69T decade) · guide §4.9/App J · §2 interdependency |
| The ethic's optimality argument | `Militarycodeofethics.md` §9 | STATED — argued comparison + three kill-conditions; only the empire-bound figures are derived | `--legacy` ($27.0B + $20.0B) · register entries |
| The six-gate statute form | `setupguide.md` App F + §0 | STATED — the form every law walks; harm, instrument, cost booked, bound, sunset, test | same — three gates live in-engine via the know-nothing downfall |
| The authority pattern | `GAPS.md` §4 + `setupguide.md` App H | STATED — the five-part rule for filling seams: named, harm-bounded, replicable, sunset/reviewable, non-profit | same — the precondition constraining every `OPEN_SEAMS` entry |

Selftest coverage: "export carries the stated doctrines" · "every stated
doctrine is complete — name, doctrine, source, closes_when" · "every
doctrine constant appears in some tab" (STATED_DOCTRINES is in the
Doctrines tab's constants and in `_OVERALL_CONSTANTS`).

**The mannerisms** — `MANNERISMS` in SECTION 1 mirrors §VIB's eight
conduct instructions, each with the mechanism that assumes it: book
your hours (Time Ledger) · state your reasons (stated-reasons office)
· refuse the compulsion (siphon machinery) · file honestly (every
ledger) · serve when drawn (sortition) · vote the reason (count +
Life Vote) · hold a surplus (clearing wage + basket) · produce what
you can (autonomy + floor). Selftest: "every mannerism names the
mechanism that assumes it."

## 3. The unmodeled layer — no engine line, by design (enumerated in `UNMODELED_ITEMS`)

| Item | Register | Why no engine line |
|---|---|---|
| Forced-help logistics (airlift, perimeter cost) | `GAPS.md` UNMODELED | logistics estimate awaiting a real cost model |
| Recruitment-channel effect | `GAPS.md` UNMODELED | field measurement owed — any defended-delivery mission's published tonnage vs incident rate |
| Prosperity-state capacity / benefits / uptake | `GAPS.md` UNMODELED | county destination pilot is the first measurement path |
| Service-credit accrual/redemption parameters | `GAPS.md` UNMODELED | stated bounds (wallet not score, margin not floor) await pricing |
| Conduct sensitivity (recovery vs adherence) | `GAPS.md` UNMODELED | jitter conduct-encoded inputs — buildable, cleanest engineering item |
| The federal bridge timeline | `GAPS.md` UNMODELED | a conduct curve — schedule is a multiple of wholes fielded |
| Secession / exit | `GAPS.md` UNMODELED | stated assumption — the design presumes the union holds |
| Political will | `GAPS.md` UNMODELED | the one input money cannot buy — the model says so about itself |

## 3b. The declared limits — what the derived numbers do NOT claim (enumerated in `DECLARED_LIMITS`)

GAPS's DECLARED/UNPROVEN rows that need words rather than a number —
each carries the limit, its source, and what would close it. Views:
`--doctrines` · the Doctrines tab · `state.json` field `declared_limits`
· the Overall ledger. Completeness machine-checked inside "export
carries the mannerisms + unmodeled register."

| Limit | Source | Closes when |
|---|---|---|
| Life-Vote participation ~60% is a declared assumption | `GAPS.md` DECLARED | conduct showing up — the input re-solves if adjusted |
| The ~2-year set-straight estimate | `GAPS.md` DECLARED | field data from a real migration |
| Downfall deterrence fractions are stated parameters, not measurements | `GAPS.md` DECLARED | empirical measurement against a pilot |
| No field data — every bottom-line figure is a model output | `GAPS.md` UNPROVEN | the county pilot — one floor item, one verifiable count, measured |

## 3c. The open seams — the charter's own undecided edges (enumerated in `OPEN_SEAMS`)

GAPS §3-§4's non-closed rows, machine-enumerable: every place the
charter is deliberately quiet, with its status and the decision owed.
Views: `--doctrines` · the Doctrines tab · `state.json` field
`open_seams` · the Overall ledger. The export check validates every
entry's completeness and constrains statuses to UNWRITTEN / UNDECIDED /
DRAFTED. Every deciding body must satisfy the authority pattern
(named · stated-harm bounded · replicable · sunset/reviewable ·
unable to profit from its own decisions).

| Seam | Status | The decision owed |
|---|---|---|
| Life-Vote agenda-setting — who writes the questions | UNDECIDED | named authority + stated-harm rule for question-writing |
| Continuous-vote coercion | DRAFTED (App H) | unprovable-vote property + residual abstention-coercion watch; model owed |
| Emergency enforcement — the holder ignores the 7-day expiry | DRAFTED (App H) | the arithmetic ending: count counts, replication publishes, succession routes |
| Basket authority — who sets/updates the items | UNDECIDED | named maintainer + stated-harm rule |
| Plain-feed certification | UNDECIDED | standards office + criteria + appeal path |
| Mechanic classification — compulsion vs. play | UNDECIDED | classification body + criteria |
| Charter-critical boundary — the 15% stake's reach | UNDECIDED | classification list + review cadence |
| Governance friction — Life Vote seat vs. board majority | DRAFTED (App H) | seat bounded below operating control |
| Crypto's externality — the mining bill unbooked | DRAFTED (App H) | both honest options written; decision owed |
| Workforce transition — civil service under the Corps Code | DRAFTED (App H) | Code applies forward; re-oath or stated terms |
| Service-sentence conversion — harm → hours | UNDECIDED | published conversion table bounded at parity |
| Service supervision — who schedules/verifies | UNDECIDED | named office + verification trail |
| The service bench — labor farmed for revenue | UNDECIDED | no-feed-the-collector applied to service |
| Panel vs. chamber — the tie unrulled | UNDECIDED | which decides + who reviews the decider |
| Charter amendment mechanics — how the design changes itself | UNWRITTEN | a stated process; the widest single seam |
| Office terms — do offices sunset | UNDECIDED | term doctrine |
| Branch dispute resolution — four branches disagreeing | UNDECIDED | court-of-last-instance for the machinery |
| Territories, DC, tribal nations — non-state members | UNWRITTEN | whether machinery + moving vote extend there |
| Service-sentence administration — the calendar's owner | UNDECIDED | the administrative owner, named |

## 4. The documentation layer — guide content, not model content

`setupguide.md` (phases, statutes, citizen field craft, appendices),
`README.md` / `PLAIN.md` / `BRIEF.md` / `OVERVIEW.md` framing, `GAPS.md` register,
`Militarycodeofethics.md` doctrine, `CONTRIBUTING.md` working rules,
`charts/README.md` captions, this file — implementation and
argument, not solver inputs. Their engine-side obligations are the
mirroring checks below, not constants.

## 5. The drift-catchers — what keeps this file honest

| What could drift | The selftest check that catches it |
|---|---|
| Docs cite a number the engine no longer produces | "the docs' headline numbers match the live solve" — scans **nine** docs: README, OVERVIEW, PLAIN.md, newgovernment.md, BRIEF (drag, RII, capture, dividends, outlay), setupguide (+$85.8B yr-one, $8.69T decade, year 30/14 — re-simulated via `simulate_decade()`), Militarycodeofethics ($27.0B + $20.0B), GAPS.md (residuals 1.35%/2.52%, resilience 98.65%, $34/hr, 15.9B hrs), and **this file** (all five register names + `--doctrines` must appear); covers the seven headline tokens **plus** OVERVIEW's channel-anchor table (returns $413.4B/$83.8B/$598.5B/$409.7B, $6,520 markup, 86.1B hrs, $13.60 wage, residuals, $102.8B cost, $15.1B booked floor) and PLAIN's derived figures ($5,156/person, $540.6B time booked, $28,643 lift) |
| Docs cite the wrong check count | "docs carry this run's check count" (213) — scans README, PLAIN.md, OVERVIEW, newgovernment.md |
| PLAIN.md missing or losing its check-yourself block | "the docs' plain-language front doors exist" |
| A view added without REFERENCE.md regeneration | "the docs mirror every view the program renders — REFERENCE.md must cover every tab" |
| A flag added without a docstring line | "every CLI flag is listed in the docstring RUN surface" |
| A tab without plain-words entry | "every report opens in plain words" + "every UI tab explains itself (blurb)" |
| A stated doctrine left incomplete | "every stated doctrine is complete" |
| Export missing the register | "export carries the stated doctrines" |
| Glossary missing a doctrine term | "the plain-words glossary defines the vocabulary" — requires footing, stated doctrine, mannerism, unmodeled, seam, declared limit, service credit, negation gate, moving vote |
| A downfall counter silently dead | each counter's `check` evaluated live — "--downfalls" prints BROKEN |

*The honest status line: every derived figure in the docs traces to
`solve()`; every stated doctrine traces to `STATED_DOCTRINES`; every
unmodeled item to `UNMODELED_ITEMS`; every declared limit on what the
numbers claim to `DECLARED_LIMITS`; every undecided edge to
`OPEN_SEAMS`; and the whole mapping is machine-checked on every
`--selftest` run.*
